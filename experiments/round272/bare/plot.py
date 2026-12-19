from pathlib import Path
from html import escape
ink='#122e44';mid='#465e72';teal='#00756d';warm='#b34917';grid='#c9dce4';bg='#f8fcfb';violet='#67498a';blue='#2e67a7'
a=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1540" height="1090" viewBox="0 0 1540 1090" font-family="Arial,sans-serif"><rect width="1540" height="1090" fill="{bg}"/>']
def text(x,y,s,c=ink,size=23,bold=400,anchor='start'):
    a.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}" font-weight="{bold}" text-anchor="{anchor}">{escape(str(s))}</text>')
def line(x,y,x1,y1,c=grid,w=2,dash=''):
    a.append(f'<line x1="{x}" x2="{x1}" y1="{y}" y2="{y1}" stroke="{c}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
def dot(x,y,c,r=7):
    a.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" stroke="{bg}" stroke-width="2"/>')
import subprocess
import math,json
def curve(points,col,width=4,dashed=''):
    p=' '.join(f'{x},{y}' for x,y in points)
    a.append(f'<polyline points="{p}" fill="none" stroke="{col}" stroke-width="{width}" stroke-dasharray="{dashed}"/>')
def save(name):
    Path(name+'.svg').write_text(''.join(a)+'</svg>')
    subprocess.run(['rsvg-convert',name+'.svg','-o',name+'.png'],check=True)
def key(x,y,c,s):
    line(x,y,x+36,y,c,6)
    text(x+48,y+8,s,c,23,700)
