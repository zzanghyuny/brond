# -*- coding: utf-8 -*-
"""BRAND INSIGHT 공용 경로. 편마다 작업 폴더는 BI_WORK(기본 /home/claude/bi/epNN)."""
import os
LIB = os.path.dirname(os.path.abspath(__file__))
BI = os.path.dirname(LIB)                       # scripts/brand-insight
REPO = os.path.dirname(os.path.dirname(BI))     # 저장소 루트
SCRIPTS = os.path.join(REPO, 'scripts')
WORK = os.environ.get('BI_WORK', '/home/claude/bi/work')
