#!/usr/bin/env python
# -*- coding: UTF-8 -*-

msg='''!"#$%&'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\]^_` Aabcdefghijklmnopqrstuvwxyz{|}~ aกัขิฃีคึฅืฆุงูจฺฉ็ช่ซ้ฌ๊ญ๋ญุฎ์ฏํฐ๎ฐูฑั่ฒิ้ณี๊ดื๋ติ์ถะทาธำน่ำเบี่แปิํโผใฝ่ไพฟ้ภมยรฤๅลฦวศษสหฬอฮฯๆ ฿๏๐๑๒๓๔๕ ๖๗๘๙๚๛ ก่ป่ฝ้ฟ๊ฬ๋ mrnrtodocode คฅศ ดตฒ'''
print '''\
<html>
<head>
<meta http-equiv="Content-Type" content="text/html; charset=utf-8" />
<style>
  html {font-family: "Taeyhom";}
  p {margin-left: 20px; text-indent: -20px;}
  .biw {background: #000;
    color: #fff;}
  .red {color: #f00;}
'''
for i in range(9,50):
    print ".s%s {font-size: %spx;}" % (i,i,)

print '''\
</style>
</head>
<body>
'''
for i in range(9,50):
    print '<p class="s%s"><span><font color="red">%s </font></span>%s</p>' % (i,i,msg,)
    if i == 15:
        print '<p class="s%s biw"><span><font color="red">%s </font></span><span class="red">white in black:</span> %s</p>' % (i,i,msg,)
        
print '''\
</body>
</html>
'''
