"""네이버판 원고 섹션 간격 정리 (2026.01.01 Paul 지시).
네이버 에디터는 붙여넣을 때 h2 margin 같은 CSS를 무시하므로, 섹션 사이를
'빈 줄 + 구분선 + 제목'으로 눈에 보이게 만든다. 여러 번 실행해도 같다.
사용: python3 naver_spacing.py <원고.html> ...   (제자리 수정)
"""
import re, sys

MARK = ''
H2_STYLE = 'font-size:20px;font-weight:800;line-height:1.5;margin:0 0 14px'
HR = '<hr style="border:0;border-top:1px solid #ccc;margin:0">'


def space_sections(s):
    s = s.replace(MARK, '')
    # 이전에 넣은 간격 블록 제거(재실행 안전)
    s = re.sub(r'<p>&nbsp;</p>\s*<hr style="border:0;border-top:1px solid #ccc;margin:0">\s*<p>&nbsp;</p>\s*', '', s)
    s = re.sub(r'<p>&nbsp;</p>\s*', '', s)
    s = re.sub(r'(</p>|</h2>|</table>)(<)', r'\1\n\2', s)  # 한 줄로 붙은 원고 풀기
    head, body = s.split('<body>', 1)

    def h2(m):
        inner = m.group(2)
        return (f'<p>&nbsp;</p>\n{HR}\n<p>&nbsp;</p>\n'
                f'<h2 style="{H2_STYLE}">{inner}</h2>')
    body = re.sub(r'<h2([^>]*)>(.*?)</h2>', h2, body, flags=re.S)
    # 사진 출처 캡션 아래 본문이 이어질 때 한 줄 띄움
    body = re.sub(r'(<p style="font-size:13px;color:#666;text-align:center">[^\n]*</p>)\n(<p>(?!<img))',
                  r'\1\n<p>&nbsp;</p>\n\2', body)
    # 그림 단락 바로 뒤에 본문이 이어질 때도 한 줄 띄움
    body = re.sub(r'(<p><img [^>]*></p>)\n(<p>(?!<img))', r'\1\n<p>&nbsp;</p>\n\2', body)
    return head + '<body>' + body


if __name__ == '__main__':
    for f in sys.argv[1:]:
        t = open(f, encoding='utf-8').read()
        open(f, 'w', encoding='utf-8').write(space_sections(t))
