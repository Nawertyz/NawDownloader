from pathlib import Path
import os
import runpy
import unittest
from unittest.mock import patch

class RetryWorkflow(unittest.TestCase):
    def test_retry_same_pair_once(self):
        with patch.dict(os.environ, NAW_RETRY_429='1'):
            actions=runpy.run_path(str(Path(__file__).with_name('build.py')))['A']
        params=[a['WFWorkflowActionParameters'] for a in actions]
        calls=[i for i,p in enumerate(params) if str(p.get('WFURL')).endswith('/download/videos')]
        first,second=calls
        self.assertEqual(params[first]['WFJSONValues'],params[second]['WFJSONValues'])
        self.assertTrue(any(p.get('WFConditionalActionString')=='RATE_LIMITED' for p in params[first:second]))
        self.assertEqual([p['WFDelayTime'] for p in params[first:second] if 'WFDelayTime' in p],[61])
        self.assertFalse(any(a['WFWorkflowActionIdentifier'].endswith('.savetocameraroll') for a in actions[first:second]))
