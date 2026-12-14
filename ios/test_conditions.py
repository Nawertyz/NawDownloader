"""Check emitted plist branching using Shortcuts' numeric operator table."""
import re, unittest, plistlib
from build import workflow

def taken(p, value):
    has_value = value is not None and value != '' and value != []
    return {100:has_value,101:not has_value}[p['WFCondition']]

class Guards(unittest.TestCase):
    def setUp(self):
        self.actions=plistlib.loads(plistlib.dumps(workflow))['WFWorkflowActions']
        self.params=[a['WFWorkflowActionParameters'] for a in self.actions]
    def test_share_reaches_post(self):
        regex=self.params[0]['WFMatchTextPattern']
        guard=self.params[1]
        self.assertEqual(guard['WFInput']['Variable']['Value']['OutputUUID'],self.params[0]['UUID'])
        self.assertTrue(self.actions[2]['WFWorkflowActionIdentifier'].endswith('.alert'))
        self.assertTrue(self.actions[3]['WFWorkflowActionIdentifier'].endswith('.exit'))
        self.assertEqual(self.params[4]['GroupingIdentifier'],guard['GroupingIdentifier'])
        self.assertEqual(self.params[6]['WFCondition'],2)
        self.assertEqual(self.params[6]['WFNumberValue'],1)
        close=next(i for i,p in enumerate(self.params) if p.get('GroupingIdentifier')==self.params[6]['GroupingIdentifier'] and p.get('WFControlFlowMode')==2)
        self.assertTrue(self.params[close+3]['WFURL'].endswith('/api/inspect'))
        for url in ['https://vt.tiktok.com/ZSswNWY9g/', 'https://www.tiktok.com/@name/video/123?x=1&y=2','https://v.douyin.com/abc/']:
            for shared in (url,'Xem video đầy đủ ngay! '+url+' TikTok'):
                result=re.findall(regex,shared)
                self.assertFalse(taken(guard,result),shared)
                self.assertEqual(result[0],url)
        for shared in ('','Xem video đầy đủ ngay!', 'https://vt.tiktok.com.example.org/a'):
            self.assertTrue(taken(guard,re.findall(regex,shared)))
    def test_required_values(self):
        checked=0
        for i,p in enumerate(self.params):
            if p.get('WFCondition') not in (100,101):continue
            alert=self.params[i+1].get('WFAlertActionMessage','')
            if not alert or 'trùng' in alert:continue
            checked+=1
            for val in [None,'',[]]:self.assertTrue(taken(p,val),alert)
            for val in ['abc',True,1,[1]]:self.assertFalse(taken(p,val),alert)
        self.assertGreaterEqual(checked,10)
    def test_file_and_duplicate_branches(self):
        seen=set()
        for i,p in enumerate(self.params):
            pattern=p.get('WFMatchTextPattern')
            if not isinstance(pattern,str) or i<next(j for j,k in enumerate(self.params) if str(k.get('WFURL')).endswith('/api/inspect')):continue
            if pattern=='^json$':cases=[('json',True),('mp4',False)]
            elif 'Ảnh' in pattern and '(?=' in pattern:cases=[('Ảnh 1\nẢnh 1',True),('Ảnh 1\nẢnh 2',False)]
            elif pattern in ('^mp4$','^m4a$','^zip$','^(jpe?g|png|webp)$'):
                cases=[('jpg' if 'png' in pattern else pattern[1:-1],False),('json',True),('',True)]
            else:continue
            seen.add(pattern)
            for value,expected in cases:
                self.assertEqual(taken(self.params[i+1],re.findall(pattern,value)),expected,pattern)
        self.assertEqual(len(seen),6)
    def test_photo_platform_gate(self):
        platform=next(p['UUID'] for p in self.params if p.get('WFDictionaryKey')=='platform')
        begin=next(i for i,p in enumerate(self.params) if p.get('WFConditionalActionString')=='image')
        end=next(i for i,a in enumerate(self.actions) if i>begin and a['WFWorkflowActionIdentifier'].endswith('.repeat.each'))
        guards=[(i,p) for i,p in enumerate(self.params) if begin<i<end and 'WFMatchTextPattern' in p]
        self.assertEqual(len(guards),1)
        i,g=guards[0]
        self.assertEqual(g['text']['Value']['attachmentsByRange']['{0, 1}']['OutputUUID'],platform)
        for name in ['douyin','tiktok','other','douyin.example','']:
            matches=re.findall(g['WFMatchTextPattern'],name)
            self.assertEqual(taken(self.params[i+1],matches),name not in ['tiktok','douyin'])
        self.assertTrue(any(p.get('WFDictionaryKey')=='downloadable' for p in self.params[end:]))
    def test_douyin_share_with_caption(self):
        url='https://v.douyin.com/Example_42/'
        payload='5.87 复制打开抖音，看看【示例的图文作品】# 花束... '+url+' E@x 04/06 :4pm xse:/'
        self.assertEqual(re.findall(self.params[0]['WFMatchTextPattern'],payload),[url])
    def test_original_only(self):
        i,= [j for j,p in enumerate(self.params) if p.get('WFHTTPMethod')=='GET']
        token=self.params[i]['WFURL']['Value']['attachmentsByRange']['{0, 1}']
        j=next(n for n,p in enumerate(self.params) if p['UUID']==token['OutputUUID'])
        pattern=self.params[j]['WFMatchTextPattern']
        src=self.params[j]['text']['Value']['attachmentsByRange']['{0, 1}']
        self.assertTrue(any(p.get('WFDictionaryKey')=='originalUrl' and p['UUID']==src['OutputUUID'] for p in self.params))
        self.assertNotIn('thumbnail',[p.get('WFDictionaryKey') for p in self.params])
        for url in ['https://p5-ex-gddgtc-sign.douyinpic.com/a.image?x=1&y=2','https://p9-sign.douyinpic.com/ab']:
            self.assertEqual(re.findall(pattern,url),[url])
        for url in ['https://douyinpic.com.evil.org/x','http://douyinpic.com/a','https://douyinpic.com@invalid.test/a','https://localhost/a','https://douyinpic.com/a b']:
            self.assertFalse(re.findall(pattern,url))
        self.assertTrue(self.actions[i+1]['WFWorkflowActionIdentifier'].endswith('detect.images'))
    def test_sparse_douyin_selection(self):
        pattern=next(p['WFMatchTextPattern'] for p in self.params if isinstance(p.get('WFMatchTextPattern'),dict) and 'Ảnh' in str(p))
        def selected(ids,chosen):
            return [i for i in ids if re.search(pattern['Value']['string'].replace('\ufffc',str(i)),chosen)]
        self.assertEqual(selected([1,2,11,23],'Ảnh 11\nẢnh 23'),[11,23])
        for n in (1,6,15,34):
            ids=list(range(1,n+1))
            self.assertEqual(selected(ids,'\n'.join('Ảnh '+str(i) for i in ids)),ids)
    def test_recovery_requires_failure_and_no_snapshot(self):
        calls=[i for i,p in enumerate(self.params) if str(p.get('WFURL')).endswith('/api/inspect')]
        self.assertEqual(len(calls),2)
        body=self.params[calls[0]+1:calls[1]]
        self.assertEqual([p['WFDictionaryKey'] for p in body if 'WFDictionaryKey' in p],['ok','snapshotId','error'])
        gates=[p for p in body if 'WFCondition' in p]
        self.assertEqual([p['WFCondition'] for p in gates],[4,101,4])
        self.assertEqual(gates[0]['WFNumberValue'],0)
        self.assertEqual(gates[2]['WFConditionalActionString'],'DOUYIN_PUBLIC_METADATA_UNAVAILABLE')
        self.assertFalse(any(p.get('WFControlFlowMode')==2 for p in body))
    def test_batch_pairs_and_exact_duplicate_urls(self):
        patterns=[p['WFMatchTextPattern'] for p in self.params if isinstance(p.get('WFMatchTextPattern'),str)]
        unique=next(s for s in patterns if '(?-i:' in s)
        pair=next(s for s in patterns if s.startswith('https://'))
        for n in (2,3,15,34,101):
            urls=['https://vt.tiktok.com/Item'+str(i)+'/?a=b&c=d' for i in range(n)]
            selected=re.findall(unique,'\n'.join([urls[0]]+urls))
            self.assertEqual(selected,urls)
            pairs=re.findall(pair,'\n'.join(selected))
            self.assertEqual(len(pairs),(n+1)//2)
            self.assertEqual([v for p in pairs for v in p.splitlines()],urls)
        self.assertEqual(len(re.findall(unique,'https://vt.tiktok.com/A/\nhttps://vt.tiktok.com/a/')),2)
    def test_mp4_save_requires_zip_and_new_digest(self):
        i,=[j for j,p in enumerate(self.params) if str(p.get('WFURL')).endswith('/download/videos')]
        actions=[a['WFWorkflowActionIdentifier'].split('actions.')[-1] for a in self.actions]
        end=actions.index('exit',i)
        block=actions[i:end]
        self.assertEqual(block.count('notification'),1)
        self.assertEqual(block.count('savetocameraroll'),1)
        self.assertLess(block.index('savetocameraroll'),block.index('math'))
        self.assertLess(block.index('hash'),block.index('savetocameraroll'))
        guards=[p for p in self.params[i:end] if 'WFCondition' in p]
        self.assertEqual([p['WFCondition'] for p in guards],[100,100,101])
        self.assertEqual([p['WFMatchTextPattern'] for p in self.params[i:end] if isinstance(p.get('WFMatchTextPattern'),str)],['^zip$','^mp4$'])
    def test_queue_only_on_explicit_choice(self):
        actions=[a['WFWorkflowActionIdentifier'].split('actions.')[-1] for a in self.actions]
        i=actions.index('getclipboard')
        self.assertEqual(self.params[i-1]['WFConditionalActionString'],'Gom video vào bảng nhớ tạm')
        self.assertTrue(self.params[actions.index('setclipboard')]['WFLocalOnly'])
        self.assertNotIn('downloadurl',actions[i:actions.index('exit',i)])
