async (files,message,prior,options={})=>{
  const repo="bjoern-janson/hexcore",branch="autonomous-research";
  const root=options.root??"hexcore-infra-rollout-v1";
  const q=s=>"'"+s.replaceAll("'","'\''")+"'";
  const hex=s=>typeof s==="string"&&/^[0-9a-f]{40}$/.test(s);
  function unwrap(z){
    for(let i=0;i<10;i++){
      if(typeof z==="string"){try{z=JSON.parse(z);continue}catch{return z}}
      if(z?.isError)throw Error(JSON.stringify(z).slice(0,600));
      if(z?.structuredContent){z=z.structuredContent;continue}
      if(Array.isArray(z?.content)){z=z.content[0]?.text;continue}
      return z
    }
    throw Error("unrecognized connector response")
  }
  async function head(){
    return unwrap(await tools.mcp__codex_apps__github_fetch_commit({repo_full_name:repo,commit_sha:branch})).commit.sha
  }
  if(!hex(prior.head)||!hex(prior.tree)||await head()!==prior.head)throw Error("actual branch parent has changed");
  const plan=JSON.stringify({base:prior.head,base_tree:prior.tree,files});
  const header='HEXC_PLAN_'+Math.random().toString(36).slice(2);
  const c=await tools.exec_command({cmd:`set -eu
d=$(mktemp -d /tmp/hexcore-publish.XXXXXX)
cat > "$d/plan.json" <<'${header}'
${plan}
${header}
python3 ${q(root+"/prepare_candidate.py")} "$d/plan.json"`,max_output_tokens:5000,yield_time_ms:1000});
  let z=c;
  if(c.session_id)z=await tools.write_stdin({session_id:c.session_id,chars:"",yield_time_ms:30000,max_output_tokens:5000});
  if(z.exit_code!==0)throw Error("Read-only publication check did not pass: "+z.output);
  const actual=JSON.parse(z.output);
  if(!hex(actual.tree)||!Object.keys(actual.delta).length)throw Error("incomplete validated tree");
  if(options.dryRun)return {phase:"validated-local-tree",...actual};
  const entries=await Promise.all(Object.entries(actual.files).map(async([path,s])=>{
    const unit=48000, chunks=[];
    for(let i=0;i<Math.ceil(s.bytes/unit);i+=5){
      chunks.push(...await Promise.all(Array.from({length:Math.min(5,Math.ceil(s.bytes/unit)-i)},(_,j)=>i+j).
        map(async k=>{
          const x=await tools.exec_command({cmd:`dd if=${q(s.local)} bs=${unit} skip=${k} count=1 status=none | base64 -w0`,max_output_tokens:26000});
          if(x.exit_code||x.output.length!==4*Math.ceil(Math.min(unit,s.bytes-k*unit)/3))throw Error("validated source size changed: "+path);
          return x.output;
        })));
    }
    const b=unwrap(await tools.mcp__codex_apps__github_create_blob({repository_full_name:repo,encoding:"base64",content:chunks.join("")}));
    const sha=b.sha??b.blob?.sha;
    if(sha!==s.sha)throw Error("uploaded blob not the checked blob: "+path);
    return {path,type:"blob",mode:"100644",sha};
  }));
  const T=unwrap(await tools.mcp__codex_apps__github_create_tree({repository_full_name:repo,base_tree_sha:prior.tree,tree_elements:entries}));
  const remoteTree=T.sha??T.tree?.sha;
  if(remoteTree!==actual.tree)throw Error("actual GitHub tree failed exact identity check");
  const C=unwrap(await tools.mcp__codex_apps__github_create_commit({repository_full_name:repo,tree_sha:remoteTree,parent_sha:prior.head,message}));
  const sha=C.sha??C.commit?.sha;
  if(!hex(sha))throw Error("no candidate commit");
  const diff=unwrap(await tools.mcp__codex_apps__github_compare_commits({repo_full_name:repo,base:prior.head,head:sha}));
  if(diff.status!=="ahead"||diff.ahead_by!==1||diff.behind_by!==0||diff.total_commits!==1||diff.too_large||
     diff.merge_base_commit?.sha!==prior.head||diff.files?.length!==Object.keys(actual.delta).length||
     !diff.files.every(f=>actual.delta[f.filename]===f.status&&!f.previous_filename))throw Error("actual commit delta or parent differs from checked publication");
  if(await head()!==prior.head)throw Error("branch moved during preparation; no update attempted");
  if(options.beforeRefOnly)return {phase:"validated-remote-commit",head:sha,tree:remoteTree,delta:actual.delta};
  const result=unwrap(await tools.mcp__codex_apps__github_update_ref({repository_full_name:repo,branch_name:branch,expected_sha:prior.head,sha,force:false}));
  if(await head()!==sha)throw Error("updated ref not verified");
  const final={head:sha,tree:remoteTree};store("after",final);return final;
}
