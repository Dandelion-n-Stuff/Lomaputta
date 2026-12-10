#!/usr/bin/env python
import os
import sys
import dfont

#----------------------------------------
#   common routine
#----------------------------------------

def dx(s,x):
    """shift point s for distance x"""
    return """
SHPIX   %s %s
""" % (x,s)


def ix():
    """print iup[x]"""
    return """
IUP[x]
#
"""


def iy():
    """print iup[y]"""
    return """
IUP[y]
#
"""


def sx():
    return """
#
SVTCA[x-axis]
"""

def sy():
    """print svtca[y-axis]"""
    return """
#
SVTCA[y-axis]
"""


def srp0(s):
    return """
SRP0                %s
""" % (s,)

def srp1(s):
    return """
SRP1                %s
""" % (s,)

def srp2(s):
    return """
SRP2                %s
""" % (s,)

def alignrp(s):
    return """
ALIGNRP             %s
""" % (s,)

def shprp1(s):
    return """
SHP[rp1]            %s
""" % (s,)

def shprp2(s):
    return """
SHP[rp2]            %s
""" % (s,)

def f_add(s,dstr,direction="+"):
    if dstr:
        if type(dstr) == type(''):
            return f_dstr(s,dstr,direction)
        elif type(dstr) == type({}):
            return f_dstr_dict(dstr,direction)
    else:
        return ""


#---GENERATE FUNCTION OF SHORT COMMAND---
#'mdap', 'mdapn', 'mdapr', 'mdrp0b', 'mdrp0g', 'mdrp0mb', 'mdrp0mg', 'mdrp0mnb', 'mdrp0mng', 'mdrp0mnw', 'mdrp0mrb', 'mdrp0mrg', 'mdrp0mrw', 'mdrp0mw', 'mdrp0nb', 'mdrp0ng', 'mdrp0nw', 'mdrp0rb', 'mdrp0rg', 'mdrp0rw', 'mdrp0w', 'mdrpb', 'mdrpg', 'mdrpmb', 'mdrpmg', 'mdrpmnb', 'mdrpmng', 'mdrpmnw', 'mdrpmrb', 'mdrpmrg', 'mdrpmrw', 'mdrpmw', 'mdrpnb', 'mdrpng', 'mdrpnw', 'mdrprb', 'mdrprg', 'mdrprw', 'mdrpw', 'miap', 'miapn', 'miapr', 'mirp0b', 'mirp0g', 'mirp0mb', 'mirp0mg', 'mirp0mnb', 'mirp0mng', 'mirp0mnw', 'mirp0mrb', 'mirp0mrg', 'mirp0mrw', 'mirp0mw', 'mirp0nb', 'mirp0ng', 'mirp0nw', 'mirp0rb', 'mirp0rg', 'mirp0rw', 'mirp0w', 'mirpb', 'mirpg', 'mirpmb', 'mirpmg', 'mirpmnb', 'mirpmng', 'mirpmnw', 'mirpmrb', 'mirpmrg', 'mirpmrw', 'mirpmw', 'mirpnb', 'mirpng', 'mirpnw', 'mirprb', 'mirprg', 'mirprw', 'mirpw'
#
#usage: mdrp0rg(0)
#output:MDRP[rp0,rnd,grey]      0
#
for i in dfont.short_cmd_dict.keys():
    if i[:2] in ['MD']:     #move direct require 2 arguments
        exec '''
def %s(s,dstr="",direction="+"):
    return """
%s      %s """ %s (s,) + f_add(s,dstr,direction)
''' % (i.lower(), dfont.short_cmd_dict[i], '%s','%', )
    else:                   #move indirect require 3 arguments
        exec '''
def %s(cvt,s,dstr="",direction="+"):
    return """
%s      %s %s """ %s (cvt,s,) + f_add(s,dstr,direction)
''' % (i.lower(), dfont.short_cmd_dict[i], '%s','%s','%', )



def mdap(s,dstr=""):
    return """
MDAP[rnd]           %s
""" % (s,) + f_add(s,dstr)



def test_li(li):
    """test is it list or tuple"""
    if type(li) not in [ type([]),type(()) ]:
        raise "Error in f_ip, variable type must be list (or tuple)."
    return True

def f_ip(li):
    """add interpolate from list"""
    test_li(li)

    if not li:
        return ""

    n = len(li)
    if n < 3:
        temp = '\n'.join( ["IP        %s" % (e,) for e in li] )
    else:
        t = " ".join( ["%s " % l for l in li] )
        temp = """
SLOOP       %s
IP          %s
""" % (n, t,)
    return temp


def add_ip(s1,s2, li):
    """interpolate from srp1,srp2"""
    if not li:
        return ""

    return pl("""
SRP1        %s              #s1
SRP2        %s              #s2
""" % (s1,s2,)
        , f_ip(li)
        )

def ip_round(s1,s2,s3,ds="",direction='+'):
    """interpolate point 3 from 1,2 and round"""
    return pl(add_ip(s1,s2,[s3]), mdapr(s3,ds,direction))
       

def f_skel_m_rp(s1,s2, s3,li, cmd='', direction='orthog'):
    """Move point in [li] across/along the line s1,s2. 
    *** It use current position.
    """
    test_li(li)

    if not li:
        return ""

    return pl(""
        , "SDPVTL[orthog] %s %s" % (s1,s2,)
        , srp0(s3)
        , '\n'.join( ["%s  %s" % (cmd, e,) for e in li] )
        )

def fo_mirp(s1,s2,s3,cvt3,li, direction='orthog',parm='min,rnd,grey'):
    return f_skel_m_rp(s1,s2, s3,li 
            , cmd='MIRP[%s]   %s' % (parm,cvt3,) 
            , direction='orthog')

def fp_mirp(s1,s2,s3,cvt3,li, direction='orthog',parm='min,rnd,grey'):
    return fo_mirp(s1,s2,s3,cvt3,li,direction=direction,parm=parm)

def fo_mdrp(s1,s2, s3,li, direction='orthog',parm='grey'):
    return f_skel_m_rp(s1,s2, s3,li
            , cmd='MDRP[%s]' % (parm,)
            , direction='orthog')

def fp_mdrp(s1,s2, s3,li, direction='parallel',parm='grey'):
    return fo_mdrp(s1,s2,s3,li,direction=direction,parm=parm)


def ax(s):
    return "#ax#" + s.strip() + '\n'

def ay(s):
    return "#ay#" + s.strip() + '\n'

#----------------------------------------
def pl(*l):
    return '\n'.join(l)

def packline(*l):
    #use comment '#ax#' to append the line after IUP[x]
    #and comment '#ay#' to append the line after IUP[y]
    #*** no line-break before ***
    lax = []
    lay = []
    lcode = []
    for linegroup in l:
        line = linegroup.split('\n')
        i = 0
        while i < len(line):
            line[i] = line[i].strip()
            if line[i]:
                if line[i][:4].lower() == '#ax#':
                    lax.append(line[i][4:])
                    while i+1<len(line) and (line[i+1]=='' or line[i+1][0] == '#') and line[i+1][:4].lower() not in ['#ax#','#ay#']:
                        lax.append(line[i+1])
                        i += 1
                elif line[i][:4].lower() == '#ay#':
                    lay.append(line[i][4:])
                    while i+1<len(line) and (line[i+1]=='' or line[i+1][0] == '#') and line[i+1][:4].lower() not in ['#ax#','#ay#']:
                        lay.append(line[i+1])
                        i += 1
                else:
                    lcode.append(line[i])
                if line[i][:6].upper() == 'IUP[X]':
                    for x in lax:
                        lcode.append(x)
                        lax = []
                elif line[i][:6].upper() == 'IUP[Y]':
                    for y in lay:
                        lcode.append(y)
                        lay = []
            i += 1
    if [l for l in lax if l]:
        lcode.append('#code remain in x:')
        lcode.extend(lax)
    if [l for l in lay if l]:
        lcode.append('#code remain in y:')
        lcode.extend(lay)
    return '\n'.join([ line for line in lcode if line ])

#------------------------------------------------
def swap_dstr(dstr):
    return dstr.replace('+','*').replace('-','+').replace('*','-')

def mul_dstr(dstr,m=1):   #multiply dstr by m and sum same ppem
    l = [ i for i in dstr.split(" ") if i ]
    d = {}
    for i in l:
        if '+' in i:
            a = i.split('+')
            if d.has_key(a[0]):
                d[a[0]] += int(a[1])
            else:
                d[a[0]] = int(a[1])
        else:   #-
            a = i.split('-')
            if d.has_key(a[0]):
                d[a[0]] += -int(a[1])
            else:
                d[a[0]] = -int(a[1])
    l = []
    for i,j in d.iteritems():
        if j < 0:
            p = '-'
        else:
            p = '+'
        x = int(j * m)
        a = abs(x) / 8
        b = abs(x) % 8
        if b:
            l.append('%s%s%s ' % (i,p,8,) * a + '%s%s%s ' % (i,p,b,))
        else:
            l.append('%s%s%s ' % (i,p,8,) * a)
    return ''.join(l)
        
def sum_dstr(dstr):
    return mul_dstr(dstr,m=1)

def f_dstr(s,dstr="",direction="+",aip="", func='f_deltap'):
    """render deltap string"""
    #dstr = "9-5 10-4 11-4 12-3 13-3 14-2 15-2 16-2"
    #aip = "#ax#"   #or "#ay#" (insert after interpolate in x or y direction)
    #return "f_deltap %s 9-5 %s 10-4 ..."
    if not dstr:
        return ""
    if direction == "-":
        #inverse delta string
        dstr = swap_dstr(dstr)
    #sum same ppem
    dstr = sum_dstr(dstr)
    ld = [i for i in dstr.split(' ') if i]
    t = "%s" % (s,)
    fstr = " ".join([ "%s %s " % (t,i) for i in ld if i ]).strip()
    if fstr:
        fstr = "\n%s%s " % (aip,func,) + fstr
    return fstr

def fp_dstr(s,dstr="",direction="+",aip="", func='f_deltap'):
    return f_dstr(s,dstr,direction,aip,func)

def fc_dstr(s,dstr="",direction="+",aip="", func='f_deltac'):
    return f_dstr(s,dstr,direction,aip,func)

def f_dstr_dict(dstr_dict={},direction="+",aip=""):
    if direction == "-":
        #inverse delta string
        for i,j in dstr_dict.iteritems():
            dstr_dict[i] = swap_dstr(j)
    ld = []
    for i,j in dstr_dict.iteritems():
        if j:
            ls = [k for k in j.split(' ') if k]
            t = " %s " % (i,)
            ld.append( " ".join([ " %s %s " % (t,m) for m in ls if m ]).strip() )

    fstr = " ".join(ld)
    if fstr:
        fstr = "\n%sf_deltap " % (aip,) + fstr
    return fstr
            

#------------------------------------------------
#   universal routine
#------------------------------------------------

def gen_alignrp(l,a=1):
    if a == 1:
        cmd = "ALIGNRP"
    else:
        cmd = "SHP[rp2]"
    if type(l) != type(1): #use tuple to use alignrp or shp[rp2]
        return l[0],'\n'.join(["%s %s" % (cmd,i,) for i in l[1:]])
    else:
        return l,""
        
def ip_front_stem(f0, f1,fstemw,f2, rx, dsf="", fround=70, isround=False):
    f1,addf1 = gen_alignrp(f1)
    f2,addf2 = gen_alignrp(f2,2)
    if isround:
        front_stem = mirpmrb(fstemw,f2)
    else:
        front_stem = mirpmb(fstemw,f2)
    return pl(""
        , srp0(rx)
        , mdrp0mw(f1)
        , mirpmw(fstemw,f2)
        , add_ip(f0,f2,[f1])
        ,'SROUND %s' % (fround,)
        , mdapr(f1,dsf)
        ,'RTG'
        , addf1
        , front_stem
        , addf2
        )

def ip_middle_stem(f0, m1,mstemw,m2, r0, dsm="", mround=71, isround=False):
    m1,addm1 = gen_alignrp(m1)
    m2,addm2 = gen_alignrp(m2,2)
    if isround:
        middle_stem = mirpmrb(mstemw,m2)
    else:
        middle_stem = mirpmb(mstemw,m2)
    return pl(""
        ,'SROUND %s' % (mround,)
        , ip_round(f0,r0,m1)
        ,'RTG'
        , addm1
        , middle_stem
        , addm2
        )

#rounded stem
def iprs_front_stem(f0, f1,fstemw,f2, rx, fround=70, dsf=""):
    f1,addf1 = gen_alignrp(f1)
    f2,addf2 = gen_alignrp(f2,2)
    return pl(""
        ,'SROUND %s' % (fround,)
        , ip_round(f0,rx,f1,dsf)
        ,'RTG'
        , addf1
        , mirpmrb(fstemw,f2)
        , addf2
        )

def iprs_middle_stem(f0, m1,mstemw,m2, r0, mround=71,dsm=""):
    m1,addm1 = gen_alignrp(m1)
    m2,addm2 = gen_alignrp(m2,2)
    return pl(""
        ,'SROUND %s' % (mround,)
        , ip_round(f0,r0,m1,dsm)
        ,'RTG'
        , addm1
        , mirpmrb(mstemw,m2)
        , addm2
        )



#universal x-direction walk for rounded stem
#for 2 stems
def uxrs2(f0, f1,fstem,f2, r1,rstem,r2, r0, fround=72,rround=72,dsf="",dsr=""):
    f0,addf0 = gen_alignrp(f0)
    f1,addf1 = gen_alignrp(f1)
    f2,addf2 = gen_alignrp(f2,2)
    r1,addr1 = gen_alignrp(r1,2)
    r2,addr2 = gen_alignrp(r2)
    r0,addr0 = gen_alignrp(r0)
    return pl(""
        , mdapr(r0)
        , addr0
        , 'SROUND %s' % (rround,), mdrp0mrw(r2,dsr), 'RTG'
        , addr2
        , mirpmrb(rstem,r1)
        , addr1
#        , 'SROUND %s' % (fround,), ip_round(f0,r1,f1,dsf), 'RTG'
,mdrprg(f2)
,'SROUND %s' % (fround,), ip_round(f0,f2,f1,dsf), 'RTG'
        , addf1
        , mirpmrb(fstem,f2)
        , addf2
        )

#for 1 stem
def uxrs1(r1,rstem,r2, r0, rround=72):
    r1,addr1 = gen_alignrp(r1,2)
    r2,addr2 = gen_alignrp(r2)
    r0,addr0 = gen_alignrp(r0)
    return pl(""
        , mdapr(r0)
        , addr0
        , 'SROUND %s' % (rround,), mdrp0mrw(r2), 'RTG'
        , addr2
        , mirpmrb(rstem,r1)
        , addr1  
        )

#1 stem in front with rear touch point
def uxrs1f(f0, f1,fstem,f2, r1, r0, fround=72, rround=72):
    f0,addf0 = gen_alignrp(f0)
    f1,addf1 = gen_alignrp(f1)
    f2,addf2 = gen_alignrp(f2,2)
    r1,addr1 = gen_alignrp(r1,2)
    r0,addr0 = gen_alignrp(r0)
    return pl(""
        , mdapr(r0)
        , addr0
        , 'SROUND %s' % (rround,), mdrpmrw(r1), 'RTG'
        , addr1
        , 'SROUND %s' % (fround,), ip_round(f0,r1,f1), 'RTG'
        , addf1
        , mirpmrb(fstem,f2)
        , addf2
        )
     
#for 3 stems
def uxrs3(f0, f1,fstem,f2, m1,mstem,m2, r1,rstem,r2, r0, fround=72,mround=72,rround=72, dsf="",dsm="",dsr=""):
    f0,addf0 = gen_alignrp(f0)
    f1,addf1 = gen_alignrp(f1)
    f2,addf2 = gen_alignrp(f2,2)
    m1,addm1 = gen_alignrp(m1)
    m2,addm2 = gen_alignrp(m2,2)
    r1,addr1 = gen_alignrp(r1,2)
    r2,addr2 = gen_alignrp(r2)
    r0,addr0 = gen_alignrp(r0)
    return pl(""
        , mdapr(r0)
        , addr0
        , 'SROUND %s' % (rround,), mdrp0mrw(r2,dsr), 'RTG'
        , addr2  
        , mirpmrb(rstem,r1)
        , addr1
        , 'SROUND %s' % (fround,), ip_round(f0,r1,f1,dsf), 'RTG'
        , addf1  
        , mirpmrb(fstem,f2)
        , addf2
        , 'SROUND %s' % (mround,), ip_round(f1,r1,m1,dsm), 'RTG'
        , addm1  
        , mirpmrb(mstem,m2)
        , addm2
        )

#universal x-direction walk for unrounded stem
def gen_start_point(func,xround):
    if xround == 72:
        return func
    else:
        return pl(""
            , 'SROUND %s' % (xround,)
            , func
            , 'RTG'
            )

def uxus_go_front_stem(f0, f1,fstem,f2, rx, fround=72, dsf=""):
    f1,addf1 = gen_alignrp(f1)
    f2,addf2 = gen_alignrp(f2,2)
    if not fstem: fstem = mdrpmb
    if fstem == 'b': fstem = mdrpb
    return pl(""
        , srp0(rx)
        , mdrpg(f2)
        , gen_start_point(ip_round(f0,f2,f1,dsf),fround)
        , addf1
        , fstem(f2)
        , addf2
        )

def ipus_middle_stem(f0, m1,mstem,m2, r0, mround=72,dsm=""):
    m1,addm1 = gen_alignrp(m1)
    m2,addm2 = gen_alignrp(m2,2)
    if not mstem: mstem = mdrpmb
    if mstem == 'b': mstem = mdrpb
    return pl(""
        ,'SROUND %s' % (mround,)
        , ip_round(f0,r0,m1,dsm)
        ,'RTG'
        , addm1
        , mstem(m2)
        , addm2
        )

def uxus1(f0, r1,rstem,r2, r0, rround=72, dsr=""):
    f0,addf0 = gen_alignrp(f0)
    r1,addr1 = gen_alignrp(r1)
    r2,addr2 = gen_alignrp(r2)
    r0,addr0 = gen_alignrp(r0)
    if not rstem: rstem = mdrp0mb
    if rstem == 'b': rstem = mdrpb
    return pl(""
        , mdapr(r0)
        , addr0
        , mdrp0mw(r2)
        , mdrp0mb(r1)
        , gen_start_point(mdapr(r1,dsr),rround)
        , addr1
        , rstem(r2)
        , addr2
        )

def uxus2(f0, f1,fstem,f2, r1,rstem,r2, r0, fround=72,rround=74, dsf="",dsr=""):
    f0,addf0 = gen_alignrp(f0)
    f1,addf1 = gen_alignrp(f1)
    f2,addf2 = gen_alignrp(f2,2)
    r1,addr1 = gen_alignrp(r1)
    r2,addr2 = gen_alignrp(r2)
    r0,addr0 = gen_alignrp(r0)
    if not fstem: fstem = mdrpmb
    if fstem == 'b': fstem = mdrpb
    if not rstem: rstem = mdrp0mb
    if rstem == 'b': rstem = mdrp0b
    return pl(""
        , mdapr(r0)
        , addr0
        , mdrp0mw(r2)
        , mdrp0mb(r1)
        , gen_start_point(mdapr(r1,dsr),rround)
        , addr1
        , rstem(r2)
        , addr2
#
        , mdrpmg(f2)
        , gen_start_point(ip_round(f0,f2,f1,dsf),fround)
        , addf1
        , fstem(f2)
        , addf2
        )

def uxus3(f0, f1,fstem,f2, m1,mstem,m2, r1,rstem,r2, r0, fround=72,mround=72,rround=74, dsf="",dsm="",dsr=""):
    f0,addf0 = gen_alignrp(f0)
    f1,addf1 = gen_alignrp(f1)
    f2,addf2 = gen_alignrp(f2,2)
    m1,addm1 = gen_alignrp(m1)
    m2,addm2 = gen_alignrp(m2,2)
    r1,addr1 = gen_alignrp(r1)
    r2,addr2 = gen_alignrp(r2)
    r0,addr0 = gen_alignrp(r0)
    if not fstem: fstem = mdrpmb
    if fstem == 'b': fstem = mdrpb
    if not mstem: mstem = mdrpmb
    if mstem == 'b': rstem = mdrpb
    if not rstem: rstem = mdrp0mb
    if rstem == 'b': rstem = mdrp0b
    return pl(""
        , mdapr(r0)
        , addr0
        , mdrp0mw(r2)
        , mdrp0mb(r1)
        , gen_start_point(mdapr(r1,dsr),rround)
        , addr1
        , rstem(r2)
        , addr2
#
        , mdrpmg(f2)
        , gen_start_point(ip_round(f0,f2,f1,dsf),fround)
        , addf1
        , fstem(f2)
        , addf2
#
        , gen_start_point(ip_round(f1,r1,m1,dsm),mround)
        , addm1
        , mstem(m2)
        , addm2
        )


#----------------------------------------
#   implement routine
#----------------------------------------
pseudo_file = 'pseudo_code.txt'
inst_file = 'inst.txt'

#----------------------------------------
#   code
#----------------------------------------
def skel_gedit(txt,cvt_dict,gen_pseudo=False):
    """invoke gedit"""
    os.system('killall gedit')
    if gen_pseudo:
        f = open(pseudo_file,'w')
        #strip blank line
        lt = [i.strip() for i in txt.split('\n')]
        txt = '\n'.join([i for i in lt if i])
        f.write(txt)
        f.close()
        os.system('gedit %s &' % (pseudo_file,))
    f = open(inst_file,'w')
    f.write('\n'.join(dfont.inst_encode(txt, cvt_dict )))
    f.close()
    os.system('gedit %s &' % (inst_file,))
    return

def gedit(txt,cvt_dict):
    return skel_gedit(txt,cvt_dict,gen_pseudo=False)

def gedit_both(txt,cvt_dict):
    return skel_gedit(txt,cvt_dict,gen_pseudo=True)

def gedit_pseudo(cvt_dict,func_arg_list):
    """gedit pseudo code"""
    os.system('killall gedit')
    os.system('gedit %s' % (inst_file,))
    txt = open(inst_file).read()
    txt = '\n'.join(dfont.inst_decode(txt,cvt_dict,func_arg_list)[0])
    f = open(pseudo_file,'w')
    f.write(txt)
    f.close()
    os.system('gedit %s &' % (pseudo_file,))


