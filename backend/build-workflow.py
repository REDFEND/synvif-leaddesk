from pathlib import Path
import json,uuid
p=Path(__file__).parent
fixture=json.loads((p/'fixture.json').read_text(encoding='utf-8'))
src=json.loads((p/'node-sources.json').read_text(encoding='utf-8'))
names=['Manual Trigger','Synthetic lead intake',*src.keys()]
nodes=[]
for i,name in enumerate(names):
  node={'id':str(uuid.uuid5(uuid.NAMESPACE_URL,'synvif-leaddesk-v1/'+name)),'name':name,'type':'n8n-nodes-base.manualTrigger' if i==0 else 'n8n-nodes-base.code','typeVersion':1 if i==0 else 2,'position':[i*240,0],'parameters':{}}
  if i==1:node['parameters']={'mode':'runOnceForAllItems','language':'javaScript','jsCode':'// Fictional two-tenant fixture only. No live integrations.\nreturn [{json:'+json.dumps(fixture,ensure_ascii=False)+'}];'}
  if i>1:node['parameters']={'mode':'runOnceForAllItems','language':'javaScript','jsCode':src[name]}
  nodes.append(node)
workflow={'name':'SYNVIF LeadDesk | synthetic intake and manager draft queue','id':'SynvifLeadDesk01','active':False,'nodes':nodes,'connections':{a:{'main':[[{'node':b,'type':'main','index':0}]]} for a,b in zip(names,names[1:])},'settings':{'executionOrder':'v1'}}
(p/'workflow.json').write_text(json.dumps(workflow,ensure_ascii=False,indent=2),encoding='utf-8')
print('Created inactive importable n8n workflow with',len(nodes),'nodes.')

