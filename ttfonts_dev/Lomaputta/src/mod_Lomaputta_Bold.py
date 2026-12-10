#!/usr/bin/env python
#   #----- MODIFY pseudo_code_dict BY -----------
#   #----- SUBSTITUTE FUNCTION IN TEXT FORM -----
#   #----- TO REAL pseudo_code ------------------
#   
#   ### THIS LINE IN THE TOP
#   from dttcmd import *
#
#   ### THESE LINES IN THE BOTTOM
#   self_func = []
#   for i in dir():
#       if callable(eval(i)): self_func.append(i)
#   
#   for i in pseudo_code_dict.keys():
#       p_list = pseudo_code_dict[i].sp_listit('\n')
#       for j in range(len(p_list)):
#           if '(' in p_list[j]:
#               if p_list[j].sp_listit('(',1)[0] in self_func:
#                   l = [n for n in range(len(p_list[j])) if p_list[j][n] == ')']
#                   t = p_list[j][:l[-1]+1]
#                   p_list[j] = p_list[j].rep_listace(t, eval(t))
#       pseudo_code_dict[i] = '\n'.join(p_list)
#   

from dttcmd import *

func_arg_list = [[2, 0], [1, 0], [3, 1], [1, 1], [4, 0], [0, 1], [0, 1], [0, 1], [3, 0], [3, 0], [2, 0], [1, 0], [1, 0], [4, 0], [3, 0], [5, 0], [2, 0], [2, 0], [2, 0], [3, 0], [0, 0]]

cvt_dict = {
    'evheight_lu' : 0,   #  -422
    'vbase' : 1,   #  0
    'tvheight_num' : 2,   #  908
    'evheight' : 3,   #  1062
    'tvheight' : 4,   #  1140
    'ecvheight' : 5,   #  1450
    'estemtc' : 6,   #  218
    'cvt_7' : 7,   #  130
    'cvt_8' : 8,   #  139
    'estemt' : 9,   #  207
    'estemw' : 10,   #  240
    'tstemw' : 11,   #  240
    'ecstemw' : 12,   #  253
    'cvt_13' : 13,   #  233
    'ecstemtc': 13,  #230
    'cvt_14' : 14,   #  242
    'cvt_15' : 15,   #  214
    'cvt_16' : 16,   #  188
    'cvt_17' : 17,   #  216
    'cvt_18' : 18,   #  210
    'cvt_19' : 19,   #  175
    'cvt_20' : 20,   #  177
    'cvt_21' : 21,   #  231
    'cvt_22' : 22,   #  113
    'cvt_23' : 23,   #  133
#USER LAND
    'tvheight_num_shoot' : 24,  # 908+24=932
    'evheight_shoot' : 25,      # 1062+24=1086
    'tvheight_shoot' : 26,      # 1140+24=1164
    'ecvheight_shoot' : 27,     # 1450+27=1477
    'headstem'  : 28,    # 140
    'headdia'   : 29,    # 430
    'headstemplushole' : 30,    # 290 
    'estemwc'   : 31,   # 260
    'ecstemwc'   : 32,   # 273
    }


#USER FUNCTION
gen_cvt_func_dict = {
    #[min,black]
    'mb':   ['estem*','tstem*','stem*'],
    #[min,rnd,grey]
    'mrg':  ['headstem*','head_sara_stem','head_sara'],
    #[rp0,rnd,grey]
    '0rg':  ['headdia'],
    }

for arg,cvt_list in gen_cvt_func_dict.iteritems():
    new_list = []
    for i in cvt_list:
        if i[-1]=='*':
            c = i.strip('*')
            n = len(c)
            l = [x for x in cvt_dict.keys() if x[:n]==c]
            new_list.extend(l)
        else:
            new_list.append(i)

    for i in new_list:
        for j in ['1','1m','2','2m']:   #1=forward/bottomup, #2=reverse/topdown
            if j[-1] == 'm':    #m=move rp0
                cmd = 'mirp0'+arg
            else:
                cmd = 'mirp'+arg
            if j[0] == '1': #1=forward/bottomup, #2=reverse/topdown
                direction = '+'
            else:
                direction = '-'
            #AUTO GENERATE delta string
            try:
                exec "a = ds_%s " % (i,)
            except:
                exec "ds_%s = ''" % (i,)
            #GEN FUNC
            exec '''def %s_%s(s,direction="%s"):
    return %s("%s",s,ds_%s,direction,)
''' % (i,j,direction,cmd,i,i,)

            #GEN EXTRA FUNC FOR THIN OF estemt, tstemt
            #USE IN UPPER STEM OF kho_khai, kho_kwai
            #***PREDEFINE: ds_estemt_thin
            if i in ['estemt','estemtc','tstemt','tstemtc']:
                #AUTO GENERATE delta string
                try:
                    exec "a = ds_%s_thin " % (i,)
                except:
                    exec "ds_%s_thin = ''" % (i,)
                #GEN FUNC
                exec '''def %s_thin_%s(s,direction="%s"):
    return %s("%s",s,ds_%s_thin,direction,)
''' % (i,j,direction,cmd,i,i,)


#EXAMPLE OF CVT FUNCTION DEFINED:
#
#def estemw_1(s): = """
#   MIRP[rnd,black]    estemw s
#   f_dstr(s,"ds_estemw")
#   """
#
#def estemw_2(s): = """
#   MIRP[rnd,black]    estemw s
#   f_dstr(s,"ds_estemw",direction="-")
#   """

#----------------------------------------

def head_0(s,li,direction="+",ss=-1,l1s=-1,l2s=-1,dia="headdia"):
    exec "ds = ds_%s" % (dia,)
    if direction == "-":
        l1 = li[1]
        l2 = li[0]
        temp = l1s
        l1s = l2s
        l2s = temp
        ds = swap_dstr(ds)
        if dia == "head_sara":
            stem1 = head_sara_stem_2(l1)
            stem2 = head_sara_stem_1(l2)
        else:
            stem1 = headstem_2(l1)
            stem2 = headstem_1(l2)
    else:
        l1 = li[0]
        l2 = li[1]
        if dia == "head_sara":
            stem1 = head_sara_stem_1(l1)
            stem2 = head_sara_stem_2(l2)
        else:
            stem1 = headstem_1(l1)
            stem2 = headstem_2(l2)
    if len(li)>2:
        ip = f_ip(li[2:])
    else:
        ip = ""
    if ss >= 0:
        add_ss = alignrp(ss)
    else:
        add_ss = ""
    if l1s >= 0:
        add_l1s = shprp2(l1s)
    else:
        add_l1s = ""
    if l2s >= 0:
        add_l2s = shprp2(l2s)
    else:
        add_l2s = ""
    return pl(""
        , stem1
        , add_l1s
        , mirp0rg(dia,s,ds)
        , add_ss
        , ip
        , stem2
        , add_l2s
        )

def head1(s,li,ss=-1,l1s=-1,l2s=-1):
    #left to right
    return head_0(s,li,direction="+",ss=ss,l1s=l1s,l2s=l2s)

def head2(s,li,ss=-1,l1s=-1,l2s=-1):
    #right to left
    return head_0(s,li,direction="-",ss=ss,l1s=l1s,l2s=l2s)

def xhead0(s2,s3,direction="+",s2s=-1,s3s=-1):
    add2 = add3 = ""
    if s2s >=0 : add2 = shprp2(s2s)
    if s3s >=0 : add3 = shprp2(s3s)
    return pl(""
        , headstem_1(s2,direction=direction)
        , add2
        , headstemplushole_1(s3,direction=direction)
        , add3
        )


def xhead1(s1,s2,s3,dstr="",direction="+",s1s=-1,s2s=-1,s3s=-1):
    add1 = ""
    if s1s >=0 : add1 = alignrp(s1s)
    return pl(""
        , mdrp0rg(s1,dstr)
        , add1
        , xhead0(s2,s3,direction,s2s,s3s)
        )

def xhead2(s1,s2,s3,dstr="",direction="-"):
    return xhead1(s1,s2,s3,dstr,direction)



pseudo_fpgm = """
                           #--- PUSHB_1   0         ;PUSH Bytes
FDEF            0          ;Function DEFinition
                           #--- PUSHB_1   0         ;PUSH Bytes
SZP0            0          ;Set Zone Pointer 0
MPPEM                      ;Measure Pixels Per EM
                           #--- PUSHB_1   42        ;PUSH Bytes
LT              42 &_MPPEM_1 ; Less Than
IF              &_LT_1     ;   IF test
                           #--- PUSHB_1   74        ;PUSH Bytes
SROUND          74         ;Super ROUND
EIF                        ;    End IF
                           #--- PUSHB_1   0         ;PUSH Bytes
SWAP            0 &_arg_1  ;SWAP the top two elements on the stack
MIAP[rnd]       &_SWAP_1 &_SWAP_2 ;Move Indirect Absolute Point
RTG                        ;Round To Grid
                           #--- PUSHB_1   6         ;PUSH Bytes
CALL            6          ;CALL function
IF              &_f6_retval_1 ;   IF test
RTDG                       ;Round To Double Grid
EIF                        ;    End IF
MPPEM                      ;Measure Pixels Per EM
                           #--- PUSHB_1   42        ;PUSH Bytes
LT              42 &_MPPEM_1 ; Less Than
IF              &_LT_1     ;   IF test
RDTG                       ;Round Down To Grid
EIF                        ;    End IF
DUP             &_arg_2    ;DUPlicate top stack element
MDRP[rp0,rnd,grey] &_DUP_1    ;Move Direct Relative Point
                           #--- PUSHB_1   1         ;PUSH Bytes
SZP0            1          ;Set Zone Pointer 0
MDAP[no-rnd]    &_DUP_2    ;Move Direct Absolute Point
RTG                        ;Round To Grid
ENDF                       ;END Function definition
#ARG_COUNT=2:
#RET_COUNT=0: 
#------------------

                           #--- PUSHB_1   1         ;PUSH Bytes
FDEF            1          ;Function DEFinition
DUP             &_arg_1    ;DUPlicate top stack element
MDRP[rp0,min,white] &_DUP_1    ;Move Direct Relative Point
                           #--- PUSHB_1   12        ;PUSH Bytes
CALL            12 &_DUP_2 ;CALL function
ENDF                       ;END Function definition
#ARG_COUNT=1:
#RET_COUNT=0: 
#------------------

                           #--- PUSHB_1   2         ;PUSH Bytes
FDEF            2          ;Function DEFinition
MPPEM                      ;Measure Pixels Per EM
GT              &_MPPEM_1 &_arg_1 ;Greater Than
IF              &_GT_1     ;   IF test
RCVT            &_arg_2    ;Read Control Value Table entry
SWAP            &_RCVT_1 &_arg_3 ;SWAP the top two elements on the stack
EIF                        ;    End IF
POP             &_SWAP_1   ;POP top stack element
ENDF                       ;END Function definition
#ARG_COUNT=3:
#RET_COUNT=1: &_SWAP_2
#------------------
#STACK_REMAIN=RETURN : &_f2_retval_1
#------------------

                           #--- PUSHB_1   3         ;PUSH Bytes
FDEF            3          ;Function DEFinition
ROUND[Black]    &_arg_1    ;ROUND value
RTG                        ;Round To Grid
DUP             &_ROUND_1  ;DUPlicate top stack element
                           #--- PUSHB_1   64        ;PUSH Bytes
LT              64 &_DUP_1 ; Less Than
IF              &_LT_1     ;   IF test
POP             &_DUP_2    ;POP top stack element
                           #--- PUSHB_1   64        ;PUSH Bytes
EIF                        ;    End IF
ENDF                       ;END Function definition
#ARG_COUNT=1:
#RET_COUNT=1: 64
#------------------
#STACK_REMAIN=RETURN : &_f3_retval_1
#------------------

                           #--- PUSHB_1   4         ;PUSH Bytes
FDEF            4          ;Function DEFinition
                           #--- PUSHB_1   6         ;PUSH Bytes
CALL            6          ;CALL function
IF              &_f6_retval_1 ;   IF test
POP             &_arg_1    ;POP top stack element
SWAP            &_arg_2 &_arg_3 ;SWAP the top two elements on the stack
POP             &_SWAP_1   ;POP top stack element
ROFF                       ; Round OFF
IF              &_SWAP_2   ;   IF test
MDRP[rp0,min,rnd,black] &_arg_4    ;Move Direct Relative Point
ELSE                       ;ELSE clause
MDRP[min,rnd,black] &_arg_4    ;Move Direct Relative Point
EIF                        ;    End IF
ELSE                       ;ELSE clause
MPPEM                      ;Measure Pixels Per EM
GT              &_MPPEM_1 &_arg_1 ;Greater Than
IF              &_GT_1     ;   IF test
IF              &_arg_2    ;   IF test
MIRP[rp0,min,rnd,black] &_arg_3 &_arg_4 ;Move Indirect Relative Point
ELSE                       ;ELSE clause
MIRP[min,rnd,black] &_arg_3 &_arg_4 ;Move Indirect Relative Point
EIF                        ;    End IF
ELSE                       ;ELSE clause
SWAP            &_arg_2 &_arg_3 ;SWAP the top two elements on the stack
POP             &_SWAP_1   ;POP top stack element
                           #--- PUSHB_1   5         ;PUSH Bytes
CALL            5          ;CALL function
IF              &_f5_retval_1 ;   IF test
                           #--- PUSHB_1   70        ;PUSH Bytes
SROUND          70         ;Super ROUND
EIF                        ;    End IF
IF              &_SWAP_2   ;   IF test
MDRP[rp0,min,rnd,black] &_arg_4    ;Move Direct Relative Point
ELSE                       ;ELSE clause
MDRP[min,rnd,black] &_arg_4    ;Move Direct Relative Point
EIF                        ;    End IF
EIF                        ;    End IF
EIF                        ;    End IF
RTG                        ;Round To Grid
ENDF                       ;END Function definition
#ARG_COUNT=4:
#RET_COUNT=0: 
#------------------

                           #--- PUSHB_1   5         ;PUSH Bytes
FDEF            5          ;Function DEFinition
GFV                        ;Get Freedom Vector
NOT             &_GFV_1    ;logical NOT
AND             &_NOT_1 &_GFV_2 ;logical AND
ENDF                       ;END Function definition
#ARG_COUNT=0:
#RET_COUNT=1: &_AND_1
#------------------
#STACK_REMAIN=RETURN : &_f5_retval_1
#------------------

                           #--- PUSHB_1   6         ;PUSH Bytes
FDEF            6          ;Function DEFinition
                           #--- PUSHB_2   34 1      ;PUSH Bytes
GETINFO         1          ;GET INFOrmation
LT              &_GETINFO_1 34 ; Less Than
IF              &_LT_1     ;   IF test
                           #--- PUSHB_1   32        ;PUSH Bytes
GETINFO         32         ;GET INFOrmation
NOT             &_GETINFO_1 ;logical NOT
NOT             &_NOT_1    ;logical NOT
ELSE                       ;ELSE clause
                           #--- PUSHB_1   0         ;PUSH Bytes
EIF                        ;    End IF
ENDF                       ;END Function definition
#ARG_COUNT=0:
#RET_COUNT=1: &_NOT_1
#------------------
#STACK_REMAIN=RETURN : &_f6_retval_1
#------------------

                           #--- PUSHB_1   7         ;PUSH Bytes
FDEF            7          ;Function DEFinition
                           #--- PUSHB_2   36 1      ;PUSH Bytes
GETINFO         1          ;GET INFOrmation
LT              &_GETINFO_1 36 ; Less Than
IF              &_LT_1     ;   IF test
                           #--- PUSHB_1   64        ;PUSH Bytes
GETINFO         64         ;GET INFOrmation
NOT             &_GETINFO_1 ;logical NOT
NOT             &_NOT_1    ;logical NOT
ELSE                       ;ELSE clause
                           #--- PUSHB_1   0         ;PUSH Bytes
EIF                        ;    End IF
ENDF                       ;END Function definition
#ARG_COUNT=0:
#RET_COUNT=1: &_NOT_1
#------------------
#STACK_REMAIN=RETURN : &_f7_retval_1
#------------------

                           #--- PUSHB_1   8         ;PUSH Bytes
FDEF            8          ;Function DEFinition
SRP2            &_arg_1    ;Set Reference Point 2
SRP1            &_arg_2    ;Set Reference Point 1
DUP             &_arg_3    ;DUPlicate top stack element
IP              &_DUP_1    ;Interpolate Point
MDAP[rnd]       &_DUP_2    ;Move Direct Absolute Point
ENDF                       ;END Function definition
#ARG_COUNT=3:
#RET_COUNT=0: 
#------------------

                           #--- PUSHB_1   9         ;PUSH Bytes
FDEF            9          ;Function DEFinition
DUP             &_arg_1    ;DUPlicate top stack element
RDTG                       ;Round Down To Grid
                           #--- PUSHB_1   6         ;PUSH Bytes
CALL            6          ;CALL function
IF              &_f6_retval_1 ;   IF test
MDRP[rnd,grey]  &_DUP_1    ;Move Direct Relative Point
ELSE                       ;ELSE clause
MDRP[min,rnd,black] &_DUP_2    ;Move Direct Relative Point
EIF                        ;    End IF
DUP             &_DUP_2    ;DUPlicate top stack element
                           #--- PUSHB_1   3         ;PUSH Bytes
CINDEX          3          ;Copy the INDEXed element to the top of the stack
MD[grid]        &_CINDEX_1 &_DUP_1 ;Measure Distance
SWAP            &_MD_1 &_DUP_2 ;SWAP the top two elements on the stack
DUP             &_SWAP_1   ;DUPlicate top stack element
                           #--- PUSHB_1   4         ;PUSH Bytes
MINDEX          4          ;Move the INDEXed element to the top of the stack
MD[orig]        &_DUP_1 &_DUP_2 ;Measure Distance
                           #--- PUSHB_1   0         ;PUSH Bytes
LT              0 &_MD_1   ; Less Than
IF              &_LT_1     ;   IF test
ROLL            &_SWAP_2 &_arg_2 &_arg_3 ;ROLL the top three stack elements
NEG             &_ROLL_1   ;    NEGate
ROLL            &_NEG_1 &_ROLL_2 &_ROLL_3 ;ROLL the top three stack elements
SUB             &_ROLL_1 &_ROLL_2 ;  SUBtract
DUP             &_SUB_1    ;DUPlicate top stack element
                           #--- PUSHB_1   0         ;PUSH Bytes
LT              0 &_DUP_1  ; Less Than
IF              &_LT_1     ;   IF test
SHPIX           &_DUP_2 &_ROLL_3 ;SHift point by a PIXel amount
ELSE                       ;ELSE clause
POP             &_arg_4    ;POP top stack element
POP             &_arg_5    ;POP top stack element
EIF                        ;    End IF
ELSE                       ;ELSE clause
ROLL            &_arg_2 &_arg_3 &_arg_4 ;ROLL the top three stack elements
ROLL            &_ROLL_1 &_ROLL_2 &_ROLL_3 ;ROLL the top three stack elements
SUB             &_ROLL_1 &_ROLL_2 ;  SUBtract
DUP             &_SUB_1    ;DUPlicate top stack element
                           #--- PUSHB_1   0         ;PUSH Bytes
GT              0 &_DUP_1  ;Greater Than
IF              &_GT_1     ;   IF test
SHPIX           &_DUP_2 &_ROLL_3 ;SHift point by a PIXel amount
ELSE                       ;ELSE clause
POP             &_arg_5    ;POP top stack element
POP             &_arg_6    ;POP top stack element
EIF                        ;    End IF
EIF                        ;    End IF
RTG                        ;Round To Grid
ENDF                       ;END Function definition
#ARG_COUNT=3:
#RET_COUNT=0: 
#------------------

                           #--- PUSHB_1   10        ;PUSH Bytes
FDEF            10         ;Function DEFinition
                           #--- PUSHB_1   6         ;PUSH Bytes
CALL            6          ;CALL function
IF              &_f6_retval_1 ;   IF test
POP             &_arg_1    ;POP top stack element
SRP0            &_arg_2    ;Set Reference Point 0
ELSE                       ;ELSE clause
SRP0            &_arg_1    ;Set Reference Point 0
POP             &_arg_2    ;POP top stack element
EIF                        ;    End IF
ENDF                       ;END Function definition
#ARG_COUNT=2:
#RET_COUNT=0: 
#------------------

                           #--- PUSHB_1   11        ;PUSH Bytes
FDEF            11         ;Function DEFinition
DUP             &_arg_1    ;DUPlicate top stack element
MDRP[rp0,white] &_DUP_1    ;Move Direct Relative Point
                           #--- PUSHB_1   12        ;PUSH Bytes
CALL            12 &_DUP_2 ;CALL function
ENDF                       ;END Function definition
#ARG_COUNT=1:
#RET_COUNT=0: 
#------------------

                           #--- PUSHB_1   12        ;PUSH Bytes
FDEF            12         ;Function DEFinition
DUP             &_arg_1    ;DUPlicate top stack element
MDAP[rnd]       &_DUP_1    ;Move Direct Absolute Point
                           #--- PUSHB_1   7         ;PUSH Bytes
CALL            7          ;CALL function
NOT             &_f7_retval_1 ;logical NOT
IF              &_NOT_1    ;   IF test
DUP             &_DUP_2    ;DUPlicate top stack element
DUP             &_DUP_1    ;DUPlicate top stack element
GC[orig]        &_DUP_1    ;Get Coordinate projected onto the projection vector
SWAP            &_GC_1 &_DUP_2 ;SWAP the top two elements on the stack
GC[cur]         &_SWAP_1   ;Get Coordinate projected onto the projection vector
SUB             &_GC_1 &_SWAP_2 ;  SUBtract
ROUND[White]    &_SUB_1    ;ROUND value
DUP             &_ROUND_1  ;DUPlicate top stack element
IF              &_DUP_1    ;   IF test
DUP             &_DUP_2    ;DUPlicate top stack element
ABS             &_DUP_1    ;ABSolute value
DIV             &_ABS_1 &_DUP_2 ;    DIVide
SHPIX           &_DIV_1 &_DUP_2 ;SHift point by a PIXel amount
ELSE                       ;ELSE clause
POP             &_arg_2    ;POP top stack element
POP             &_arg_3    ;POP top stack element
EIF                        ;    End IF
ELSE                       ;ELSE clause
POP             &_arg_2    ;POP top stack element
EIF                        ;    End IF
ENDF                       ;END Function definition
#ARG_COUNT=1:
#RET_COUNT=0: 
#------------------

                           #--- PUSHB_1   13        ;PUSH Bytes
FDEF            13         ;Function DEFinition
SRP2            &_arg_1    ;Set Reference Point 2
SRP1            &_arg_2    ;Set Reference Point 1
DUP             &_arg_3    ;DUPlicate top stack element
DUP             &_DUP_1    ;DUPlicate top stack element
IP              &_DUP_1    ;Interpolate Point
MDAP[rnd]       &_DUP_2    ;Move Direct Absolute Point
DUP             &_DUP_2    ;DUPlicate top stack element
ROLL            &_DUP_1 &_DUP_2 &_arg_4 ;ROLL the top three stack elements
DUP             &_ROLL_1   ;DUPlicate top stack element
GC[orig]        &_DUP_1    ;Get Coordinate projected onto the projection vector
ROLL            &_GC_1 &_DUP_2 &_ROLL_2 ;ROLL the top three stack elements
GC[cur]         &_ROLL_1   ;Get Coordinate projected onto the projection vector
SUB             &_GC_1 &_ROLL_2 ;  SUBtract
SWAP            &_SUB_1 &_ROLL_3 ;SWAP the top two elements on the stack
ROLL            &_SWAP_1 &_SWAP_2 &_ROLL_3 ;ROLL the top three stack elements
DUP             &_ROLL_1   ;DUPlicate top stack element
ROLL            &_DUP_1 &_DUP_2 &_ROLL_2 ;ROLL the top three stack elements
SWAP            &_ROLL_1 &_ROLL_2 ;SWAP the top two elements on the stack
MD[orig]        &_SWAP_1 &_SWAP_2 ;Measure Distance
                           #--- PUSHB_1   0         ;PUSH Bytes
LT              0 &_MD_1   ; Less Than
IF              &_LT_1     ;   IF test
SWAP            &_ROLL_3 &_ROLL_3 ;SWAP the top two elements on the stack
                           #--- PUSHB_1   0         ;PUSH Bytes
GT              0 &_SWAP_1 ;Greater Than
IF              &_GT_1     ;   IF test
                           #--- PUSHB_1   64        ;PUSH Bytes
SHPIX           64 &_SWAP_2 ;SHift point by a PIXel amount
ELSE                       ;ELSE clause
POP             &_arg_5    ;POP top stack element
EIF                        ;    End IF
ELSE                       ;ELSE clause
SWAP            &_arg_5 &_arg_6 ;SWAP the top two elements on the stack
                           #--- PUSHB_1   0         ;PUSH Bytes
LT              0 &_SWAP_1 ; Less Than
IF              &_LT_1     ;   IF test
                           #--- PUSHB_1   64        ;PUSH Bytes
NEG             64         ;    NEGate
SHPIX           &_NEG_1 &_SWAP_2 ;SHift point by a PIXel amount
ELSE                       ;ELSE clause
POP             &_arg_7    ;POP top stack element
EIF                        ;    End IF
EIF                        ;    End IF
ENDF                       ;END Function definition
#ARG_COUNT=4:
#RET_COUNT=0: 
#------------------

                           #--- PUSHB_1   14        ;PUSH Bytes
FDEF            14         ;Function DEFinition
                           #--- PUSHB_1   6         ;PUSH Bytes
CALL            6          ;CALL function
IF              &_f6_retval_1 ;   IF test
RTDG                       ;Round To Double Grid
MDRP[rp0,rnd,white] &_arg_1    ;Move Direct Relative Point
RTG                        ;Round To Grid
POP             &_arg_2    ;POP top stack element
POP             &_arg_3    ;POP top stack element
ELSE                       ;ELSE clause
DUP             &_arg_1    ;DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
ROLL            &_DUP_2 &_arg_2 &_arg_3 ;ROLL the top three stack elements
MPPEM                      ;Measure Pixels Per EM
GT              &_MPPEM_1 &_ROLL_1 ;Greater Than
IF              &_GT_1     ;   IF test
DUP             &_ROLL_2   ;DUPlicate top stack element
ROLL            &_DUP_1 &_DUP_2 &_ROLL_3 ;ROLL the top three stack elements
SWAP            &_ROLL_1 &_ROLL_2 ;SWAP the top two elements on the stack
MD[grid]        &_SWAP_1 &_SWAP_2 ;Measure Distance
DUP             &_MD_1     ;DUPlicate top stack element
                           #--- PUSHB_1   0         ;PUSH Bytes
NEQ             0 &_DUP_1  ; Not EQual
IF              &_NEQ_1    ;   IF test
SHPIX           &_DUP_2 &_ROLL_3 ;SHift point by a PIXel amount
ELSE                       ;ELSE clause
POP             &_arg_4    ;POP top stack element
POP             &_arg_5    ;POP top stack element
EIF                        ;    End IF
ELSE                       ;ELSE clause
POP             &_arg_4    ;POP top stack element
POP             &_arg_5    ;POP top stack element
EIF                        ;    End IF
EIF                        ;    End IF
ENDF                       ;END Function definition
#ARG_COUNT=3:
#RET_COUNT=0: 
#------------------

                           #--- PUSHB_1   15        ;PUSH Bytes
FDEF            15         ;Function DEFinition
SWAP            &_arg_1 &_arg_2 ;SWAP the top two elements on the stack
DUP             &_SWAP_1   ;DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
DUP             &_DUP_2    ;DUPlicate top stack element
MDAP[rnd]       &_DUP_1    ;Move Direct Absolute Point
                           #--- PUSHB_1   7         ;PUSH Bytes
CALL            7          ;CALL function
NOT             &_f7_retval_1 ;logical NOT
IF              &_NOT_1    ;   IF test
SWAP            &_DUP_2 &_SWAP_2 ;SWAP the top two elements on the stack
DUP             &_SWAP_1   ;DUPlicate top stack element
IF              &_DUP_1    ;   IF test
MPPEM                      ;Measure Pixels Per EM
GTEQ            &_MPPEM_1 &_DUP_2 ;Greater Than or EQual
ELSE                       ;ELSE clause
POP             &_GTEQ_1   ;POP top stack element
                           #--- PUSHB_1   1         ;PUSH Bytes
EIF                        ;    End IF
IF              &_GTEQ_1   ;   IF test
ROLL            &_SWAP_2 &_arg_3 &_arg_4 ;ROLL the top three stack elements
                           #--- PUSHB_1   4         ;PUSH Bytes
MINDEX          4          ;Move the INDEXed element to the top of the stack
MD[grid]        &_ROLL_1 &_ROLL_2 ;Measure Distance
SWAP            &_MD_1 &_ROLL_3 ;SWAP the top two elements on the stack
ROLL            &_SWAP_1 &_SWAP_2 &_arg_5 ;ROLL the top three stack elements
SWAP            &_ROLL_1 &_ROLL_2 ;SWAP the top two elements on the stack
DUP             &_SWAP_1   ;DUPlicate top stack element
ROLL            &_DUP_1 &_DUP_2 &_SWAP_2 ;ROLL the top three stack elements
MD[grid]        &_ROLL_1 &_ROLL_2 ;Measure Distance
ROLL            &_MD_1 &_ROLL_3 &_ROLL_3 ;ROLL the top three stack elements
SWAP            &_ROLL_1 &_ROLL_2 ;SWAP the top two elements on the stack
SUB             &_SWAP_1 &_SWAP_2 ;  SUBtract
SHPIX           &_SUB_1 &_ROLL_3 ;SHift point by a PIXel amount
ELSE                       ;ELSE clause
POP             &_arg_3    ;POP top stack element
POP             &_arg_4    ;POP top stack element
POP             &_arg_5    ;POP top stack element
POP             &_arg_6    ;POP top stack element
EIF                        ;    End IF
ELSE                       ;ELSE clause
POP             1          ;POP top stack element
POP             &_SWAP_2   ;POP top stack element
POP             &_arg_3    ;POP top stack element
POP             &_arg_4    ;POP top stack element
POP             &_arg_5    ;POP top stack element
EIF                        ;    End IF
ENDF                       ;END Function definition
#ARG_COUNT=5:
#RET_COUNT=0: 
#------------------

                           #--- PUSHB_1   16        ;PUSH Bytes
FDEF            16         ;Function DEFinition
DUP             &_arg_1    ;DUPlicate top stack element
MDRP[rp0,min,white] &_DUP_1    ;Move Direct Relative Point
                           #--- PUSHB_1   18        ;PUSH Bytes
CALL            18 &_DUP_2 &_arg_2 ;CALL function
ENDF                       ;END Function definition
#ARG_COUNT=2:
#RET_COUNT=0: 
#------------------

                           #--- PUSHB_1   17        ;PUSH Bytes
FDEF            17         ;Function DEFinition
DUP             &_arg_1    ;DUPlicate top stack element
MDRP[rp0,white] &_DUP_1    ;Move Direct Relative Point
                           #--- PUSHB_1   18        ;PUSH Bytes
CALL            18 &_DUP_2 &_arg_2 ;CALL function
ENDF                       ;END Function definition
#ARG_COUNT=2:
#RET_COUNT=0: 
#------------------

                           #--- PUSHB_1   18        ;PUSH Bytes
FDEF            18         ;Function DEFinition
DUP             &_arg_1    ;DUPlicate top stack element
MDAP[rnd]       &_DUP_1    ;Move Direct Absolute Point
                           #--- PUSHB_1   7         ;PUSH Bytes
CALL            7          ;CALL function
NOT             &_f7_retval_1 ;logical NOT
IF              &_NOT_1    ;   IF test
DUP             &_DUP_2    ;DUPlicate top stack element
DUP             &_DUP_1    ;DUPlicate top stack element
GC[orig]        &_DUP_1    ;Get Coordinate projected onto the projection vector
SWAP            &_GC_1 &_DUP_2 ;SWAP the top two elements on the stack
GC[cur]         &_SWAP_1   ;Get Coordinate projected onto the projection vector
SUB             &_GC_1 &_SWAP_2 ;  SUBtract
ROUND[White]    &_SUB_1    ;ROUND value
ROLL            &_ROUND_1 &_DUP_2 &_arg_2 ;ROLL the top three stack elements
DUP             &_ROLL_1   ;DUPlicate top stack element
GC[orig]        &_DUP_1    ;Get Coordinate projected onto the projection vector
SWAP            &_GC_1 &_DUP_2 ;SWAP the top two elements on the stack
GC[cur]         &_SWAP_1   ;Get Coordinate projected onto the projection vector
SWAP            &_GC_1 &_SWAP_2 ;SWAP the top two elements on the stack
SUB             &_SWAP_1 &_SWAP_2 ;  SUBtract
ROUND[White]    &_SUB_1    ;ROUND value
ADD             &_ROUND_1 &_ROLL_2 ;       ADD
DUP             &_ADD_1    ;DUPlicate top stack element
IF              &_DUP_1    ;   IF test
DUP             &_DUP_2    ;DUPlicate top stack element
ABS             &_DUP_1    ;ABSolute value
DIV             &_ABS_1 &_DUP_2 ;    DIVide
SHPIX           &_DIV_1 &_ROLL_3 ;SHift point by a PIXel amount
ELSE                       ;ELSE clause
POP             &_arg_3    ;POP top stack element
POP             &_arg_4    ;POP top stack element
EIF                        ;    End IF
ELSE                       ;ELSE clause
POP             &_arg_2    ;POP top stack element
POP             &_arg_3    ;POP top stack element
EIF                        ;    End IF
ENDF                       ;END Function definition
#ARG_COUNT=2:
#RET_COUNT=0: 
#------------------

                           #--- PUSHB_1   19        ;PUSH Bytes
FDEF            19         ;Function DEFinition
DUP             &_arg_1    ;DUPlicate top stack element
ROLL            &_DUP_1 &_DUP_2 &_arg_2 ;ROLL the top three stack elements
DUP             &_ROLL_1   ;DUPlicate top stack element
ROLL            &_DUP_1 &_DUP_2 &_ROLL_2 ;ROLL the top three stack elements
SDPVTL[orthog]  &_ROLL_1 &_ROLL_2 ;Set Dual Projection Vector To Line
DUP             &_ROLL_3   ;DUPlicate top stack element
                           #--- PUSHB_1   3         ;PUSH Bytes
CINDEX          3          ;Copy the INDEXed element to the top of the stack
MD[orig]        &_CINDEX_1 &_DUP_1 ;Measure Distance
ABS             &_MD_1     ;ABSolute value
SWAP            &_ABS_1 &_DUP_2 ;SWAP the top two elements on the stack
ROLL            &_SWAP_1 &_SWAP_2 &_ROLL_3 ;ROLL the top three stack elements
SPVTL[orthog]   &_ROLL_1 &_ROLL_2 ;Set Projection Vector To Line
                           #--- PUSHB_1   32        ;PUSH Bytes
LT              32 &_ROLL_3 ; Less Than
IF              &_LT_1     ;   IF test
ALIGNRP         &_arg_3    ;ALIGN to Reference Point
ELSE                       ;ELSE clause
MDRP[grey]      &_arg_3    ;Move Direct Relative Point
EIF                        ;    End IF
ENDF                       ;END Function definition
#ARG_COUNT=3:
#RET_COUNT=0: 
#------------------

ENDF                       ;END Function definition
#ARG_COUNT=0:
#RET_COUNT=0: 
#------------------
"""



pseudo_code_dict = {
    '.notdef': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_5   4 7 0 24 4 ;PUSH Bytes
CALL            4 24 0 7 4 ;CALL function
                           #--- PUSHB_1   7         ;PUSH Bytes
MDAP[rnd]       7          ;Move Direct Absolute Point
                           #--- PUSHB_5   1 7 0 24 4 ;PUSH Bytes
CALL            4 24 0 7 1 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   8         ;PUSH Bytes
MDAP[rnd]       8          ;Move Direct Absolute Point
                           #--- PUSHB_1   0         ;PUSH Bytes
MDRP[rp0,rnd,white] 0          ;Move Direct Relative Point
                           #--- PUSHB_5   4 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 4 ;CALL function
                           #--- PUSHB_1   4         ;PUSH Bytes
SRP0            4          ;Set Reference Point 0
                           #--- PUSHB_2   5 1       ;PUSH Bytes
CALL            1 5        ;CALL function
                           #--- PUSHB_5   3 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 3 ;CALL function
                           #--- PUSHB_2   9 1       ;PUSH Bytes
CALL            1 9        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'A': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   5 1 0     ;PUSH Bytes
CALL            0 1 5      ;CALL function
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_3   6 5 0     ;PUSH Bytes
CALL            0 5 6      ;CALL function
                           #--- PUSHB_5   3 10 5 6 13 ;PUSH Bytes
CALL            13 6 5 10 3 ;CALL function
                           #--- PUSHB_2   3 6       ;PUSH Bytes
MIRP[min,black] estemtc 3  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   11        ;PUSH Bytes
MDAP[rnd]       11         ;Move Direct Absolute Point
                           #--- PUSHB_2   12 1      ;PUSH Bytes
CALL            1 12       ;CALL function
#u_x2(11, 5,'ecstemwc',4, 1,'ecstemwc',0, 12)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   6 10      ;PUSH Bytes
SRP1            10         ;Set Reference Point 1
SRP2            6          ;Set Reference Point 2
                           #--- PUSHB_1   9         ;PUSH Bytes
IP              9          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'B': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_2   24 6      ;PUSH Bytes
MIRP[min,black] estemtc 24 ;Move Indirect Relative Point
                           #--- PUSHB_3   1 5 0     ;PUSH Bytes
CALL            0 5 1      ;CALL function
                           #--- PUSHB_2   23 6      ;PUSH Bytes
MIRP[min,black] estemtc 23 ;Move Indirect Relative Point
                           #--- PUSHB_5   15 32 0 1 13 ;PUSH Bytes
CALL            13 1 0 32 15 ;CALL function
                           #--- PUSHB_2   15 9      ;PUSH Bytes
MIRP[min,black] estemt 15  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   33        ;PUSH Bytes
#MDAP[rnd]       33         ;Move Direct Absolute Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#MDRP[rp0,rnd,white] 0          ;Move Direct Relative Point
#                           #--- PUSHB_2   24 12     ;PUSH Bytes
#MIRP[min,black] ecstemw 24 ;Move Indirect Relative Point
#                           #--- PUSHB_1   15        ;PUSH Bytes
#SHP[rp2]        15         ;SHift Point using reference point
#                           #--- PUSHB_1   24        ;PUSH Bytes
#SRP0            24         ;Set Reference Point 0
#                           #--- PUSHB_2   28 1      ;PUSH Bytes
#CALL            1 28       ;CALL function
#                           #--- PUSHB_2   11 12     ;PUSH Bytes
#MIRP[min,black] ecstemw 11 ;Move Indirect Relative Point
#                           #--- PUSHB_1   19        ;PUSH Bytes
#DUP             19         ;DUPlicate top stack element
#MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
#SRP1            &_DUP_2    ;Set Reference Point 1
#                           #--- PUSHB_2   5 12      ;PUSH Bytes
#MIRP[min,black] ecstemw 5  ;Move Indirect Relative Point
#                           #--- PUSHB_2   34 1      ;PUSH Bytes
#CALL            1 34       ;CALL function
#                           #--- PUSHB_2   5 28      ;PUSH Bytes
#SRP1            28         ;Set Reference Point 1
#SRP2            5          ;Set Reference Point 2
#                           #--- PUSHB_1   8         ;PUSH Bytes
#IP              8          ;Interpolate Point
u_x2(33, 0,'ecstemw',(24,15), 28,'ecstemwc',11, 34)
srp0    28
mdrp[rp0,rnd,grey]  19
mirp[min,black] ecstemwc 5
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   32 24     ;PUSH Bytes
SRP1            24         ;Set Reference Point 1
SRP2            32         ;Set Reference Point 2
                           #--- PUSHB_1   11        ;PUSH Bytes
IP              11         ;Interpolate Point
                           #--- PUSHB_1   15        ;PUSH Bytes
SRP1            15         ;Set Reference Point 1
                           #--- PUSHB_1   8         ;PUSH Bytes
IP              8          ;Interpolate Point
                           #--- PUSHB_1   23        ;PUSH Bytes
SRP2            23         ;Set Reference Point 2
                           #--- PUSHB_1   5         ;PUSH Bytes
IP              5          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'C': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   4 1 0     ;PUSH Bytes
CALL            0 1 4      ;CALL function
                           #--- PUSHB_2   23 6      ;PUSH Bytes
MIRP[min,black] estemtc 23 ;Move Indirect Relative Point
                           #--- PUSHB_3   23 4 10   ;PUSH Bytes
CALL            10 4 23    ;CALL function
                           #--- PUSHB_4   64 23 1 9 ;PUSH Bytes
CALL            9 1 23 64  ;CALL function
                           #--- PUSHB_3   10 5 0    ;PUSH Bytes
CALL            0 5 10     ;CALL function
                           #--- PUSHB_2   17 6      ;PUSH Bytes
MIRP[min,black] estemtc 17 ;Move Indirect Relative Point
                           #--- PUSHB_3   17 10 10  ;PUSH Bytes
CALL            10 10 17   ;CALL function
                           #--- PUSHB_4   64 17 14 9 ;PUSH Bytes
CALL            9 14 17 64 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   26        ;PUSH Bytes
#MDAP[rnd]       26         ;Move Direct Absolute Point
#                           #--- PUSHB_1   7         ;PUSH Bytes
#MDRP[rp0,rnd,white] 7          ;Move Direct Relative Point
#                           #--- PUSHB_2   20 12     ;PUSH Bytes
#MIRP[min,black] ecstemw 20 ;Move Indirect Relative Point
#                           #--- PUSHB_2   27 1      ;PUSH Bytes
#CALL            1 27       ;CALL function
u_x2(26, 7,'ecstemw',20, (0,14),'estemw',(1,13), 27)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'D': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_2   9 6       ;PUSH Bytes
MIRP[min,black] estemtc 9  ;Move Indirect Relative Point
                           #--- PUSHB_3   1 5 0     ;PUSH Bytes
CALL            0 5 1      ;CALL function
                           #--- PUSHB_2   17 6      ;PUSH Bytes
MIRP[min,black] estemtc 17 ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   18        ;PUSH Bytes
#MDAP[rnd]       18         ;Move Direct Absolute Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#MDRP[rp0,rnd,white] 0          ;Move Direct Relative Point
#                           #--- PUSHB_2   9 12      ;PUSH Bytes
#MIRP[min,black] ecstemw 9  ;Move Indirect Relative Point
#                           #--- PUSHB_1   9         ;PUSH Bytes
#SRP0            9          ;Set Reference Point 0
#                           #--- PUSHB_2   13 1      ;PUSH Bytes
#CALL            1 13       ;CALL function
#                           #--- PUSHB_2   5 10      ;PUSH Bytes
#MIRP[min,black] estemw 5   ;Move Indirect Relative Point
#                           #--- PUSHB_2   19 1      ;PUSH Bytes
#CALL            1 19       ;CALL function
u_x2(18, 0,'ecstemw',9, 13,'ecstemwc',5, 19)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   17 9      ;PUSH Bytes
SRP1            9          ;Set Reference Point 1
SRP2            17         ;Set Reference Point 2
                           #--- PUSHB_1   5         ;PUSH Bytes
IP              5          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'E': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_2   9 6       ;PUSH Bytes
MIRP[min,black] estemtc 9  ;Move Indirect Relative Point
                           #--- PUSHB_3   1 5 0     ;PUSH Bytes
CALL            0 5 1      ;CALL function
                           #--- PUSHB_2   4 6       ;PUSH Bytes
MIRP[min,black] estemtc 4  ;Move Indirect Relative Point
                           #--- PUSHB_5   5 8 0 1 13 ;PUSH Bytes
CALL            13 1 0 8 5 ;CALL function
                           #--- PUSHB_2   5 6       ;PUSH Bytes
MIRP[min,black] estemtc 5  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   12        ;PUSH Bytes
#MDAP[rnd]       12         ;Move Direct Absolute Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#MDRP[rp0,rnd,white] 0          ;Move Direct Relative Point
#                           #--- PUSHB_2   9 12      ;PUSH Bytes
#MIRP[min,black] ecstemw 9  ;Move Indirect Relative Point
#                           #--- PUSHB_1   4         ;PUSH Bytes
#SHP[rp2]        4          ;SHift Point using reference point
#                           #--- PUSHB_3   9 0 10    ;PUSH Bytes
#CALL            10 0 9     ;CALL function
#                           #--- PUSHB_4   64 9 11 9 ;PUSH Bytes
#CALL            9 11 9 64  ;CALL function
#                           #--- PUSHB_1   2         ;PUSH Bytes
#SHP[rp2]        2          ;SHift Point using reference point
#                           #--- PUSHB_4   64 9 7 9  ;PUSH Bytes
#CALL            9 7 9 64   ;CALL function
#                           #--- PUSHB_2   13 1      ;PUSH Bytes
#CALL            1 13       ;CALL function
u_x1f(12, 0,'ecstemw',(9,5), (11,3), 13)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'F': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_3   1 5 0     ;PUSH Bytes
CALL            0 5 1      ;CALL function
                           #--- PUSHB_2   4 6       ;PUSH Bytes
MIRP[min,black] estemtc 4  ;Move Indirect Relative Point
                           #--- PUSHB_5   5 8 0 1 13 ;PUSH Bytes
CALL            13 1 0 8 5 ;CALL function
                           #--- PUSHB_2   5 6       ;PUSH Bytes
MIRP[min,black] estemtc 5  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   10        ;PUSH Bytes
#MDAP[rnd]       10         ;Move Direct Absolute Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#MDRP[rp0,rnd,white] 0          ;Move Direct Relative Point
#                           #--- PUSHB_2   9 12      ;PUSH Bytes
#MIRP[min,black] ecstemw 9  ;Move Indirect Relative Point
#                           #--- PUSHB_1   4         ;PUSH Bytes
#SHP[rp2]        4          ;SHift Point using reference point
#                           #--- PUSHB_3   9 0 10    ;PUSH Bytes
#CALL            10 0 9     ;CALL function
#                           #--- PUSHB_4   64 9 3 9  ;PUSH Bytes
#CALL            9 3 9 64   ;CALL function
#                           #--- PUSHB_4   64 9 7 9  ;PUSH Bytes
#CALL            9 7 9 64   ;CALL function
#                           #--- PUSHB_2   11 1      ;PUSH Bytes
#CALL            1 11       ;CALL function
u_x1f(10, 0,'ecstemw',(9,5), 3, 11)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'G': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   5 1 0     ;PUSH Bytes
CALL            0 1 5      ;CALL function
                           #--- PUSHB_2   24 6      ;PUSH Bytes
MIRP[min,black] estemtc 24 ;Move Indirect Relative Point
                           #--- PUSHB_3   11 5 0    ;PUSH Bytes
CALL            0 5 11     ;CALL function
                           #--- PUSHB_2   18 6      ;PUSH Bytes
MIRP[min,black] estemtc 18 ;Move Indirect Relative Point
                           #--- PUSHB_3   18 11 10  ;PUSH Bytes
CALL            10 11 18   ;CALL function
                           #--- PUSHB_4   64 18 15 9 ;PUSH Bytes
CALL            9 15 18 64 ;CALL function
                           #--- PUSHB_5   29 30 5 11 13 ;PUSH Bytes
CALL            13 11 5 30 29 ;CALL function
                           #--- PUSHB_2   29 6      ;PUSH Bytes
MIRP[min,black] estemtc 29 ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   31        ;PUSH Bytes
#MDAP[rnd]       31         ;Move Direct Absolute Point
#                           #--- PUSHB_1   8         ;PUSH Bytes
#MDRP[rp0,rnd,white] 8          ;Move Direct Relative Point
#                           #--- PUSHB_2   21 12     ;PUSH Bytes
#MIRP[min,black] ecstemw 21 ;Move Indirect Relative Point
#                           #--- PUSHB_1   21        ;PUSH Bytes
#SRP0            21         ;Set Reference Point 0
#                           #--- PUSHB_2   27 1      ;PUSH Bytes
#CALL            1 27       ;CALL function
#                           #--- PUSHB_2   2 12      ;PUSH Bytes
#MIRP[min,black] ecstemw 2  ;Move Indirect Relative Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#SHP[rp2]        0          ;SHift Point using reference point
#                           #--- PUSHB_3   27 2 10   ;PUSH Bytes
#CALL            10 2 27    ;CALL function
#                           #--- PUSHB_4   64 27 29 9 ;PUSH Bytes
#CALL            9 29 27 64 ;CALL function
#                           #--- PUSHB_2   32 1      ;PUSH Bytes
#CALL            1 32       ;CALL function
#                           #--- PUSHB_2   27 21     ;PUSH Bytes
#SRP1            21         ;Set Reference Point 1
#SRP2            27         ;Set Reference Point 2
#                           #--- PUSHB_3   11 15 5   ;PUSH Bytes
#IP              5          ;Interpolate Point
#IP              15         ;Interpolate Point
#IP              11         ;Interpolate Point
#                           #--- PUSHB_1   2         ;PUSH Bytes
#SRP1            2          ;Set Reference Point 1
#                           #--- PUSHB_1   14        ;PUSH Bytes
#IP              14         ;Interpolate Point
u_x2(31, 8,'ecstemwc',21, 28,'ecstemw',2, 32)
srp0    28
mdrp[rp0,rnd,grey]  15
mirp[min,black] ecstemwc 14
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   18 30     ;PUSH Bytes
SRP1            30         ;Set Reference Point 1
SRP2            18         ;Set Reference Point 2
                           #--- PUSHB_2   8 21      ;PUSH Bytes
IP              21         ;Interpolate Point
IP              8          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'H': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_1   7         ;PUSH Bytes
SHP[rp1]        7          ;SHift Point using reference point
                           #--- PUSHB_3   1 5 0     ;PUSH Bytes
CALL            0 5 1      ;CALL function
                           #--- PUSHB_1   5         ;PUSH Bytes
SHP[rp1]        5          ;SHift Point using reference point
                           #--- PUSHB_5   3 10 0 1 13 ;PUSH Bytes
CALL            13 1 0 10 3 ;CALL function
                           #--- PUSHB_2   3 6       ;PUSH Bytes
MIRP[min,black] estemtc 3  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   12        ;PUSH Bytes
#MDAP[rnd]       12         ;Move Direct Absolute Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#MDRP[rp0,rnd,white] 0          ;Move Direct Relative Point
#                           #--- PUSHB_2   11 12     ;PUSH Bytes
#MIRP[min,black] ecstemw 11 ;Move Indirect Relative Point
#                           #--- PUSHB_1   2         ;PUSH Bytes
#SHP[rp2]        2          ;SHift Point using reference point
#                           #--- PUSHB_1   11        ;PUSH Bytes
#SRP0            11         ;Set Reference Point 0
#                           #--- PUSHB_2   8 1       ;PUSH Bytes
#CALL            1 8        ;CALL function
#                           #--- PUSHB_1   4         ;PUSH Bytes
#SHP[rp2]        4          ;SHift Point using reference point
#                           #--- PUSHB_2   7 12      ;PUSH Bytes
#MIRP[min,black] ecstemw 7  ;Move Indirect Relative Point
#                           #--- PUSHB_2   13 1      ;PUSH Bytes
#CALL            1 13       ;CALL function
u_x2(12, 0,'ecstemw',(11,3), (8,4),'ecstemw',7, 13)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'I': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   2 1 0     ;PUSH Bytes
CALL            0 1 2      ;CALL function
                           #--- PUSHB_2   3 9       ;PUSH Bytes
MIRP[min,black] estemt 3   ;Move Indirect Relative Point
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp2]        0          ;SHift Point using reference point
                           #--- PUSHB_3   7 5 0     ;PUSH Bytes
CALL            0 5 7      ;CALL function
                           #--- PUSHB_2   6 9       ;PUSH Bytes
MIRP[min,black] estemt 6   ;Move Indirect Relative Point
                           #--- PUSHB_1   9         ;PUSH Bytes
SHP[rp2]        9          ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   12        ;PUSH Bytes
#MDAP[rnd]       12         ;Move Direct Absolute Point
#                           #--- PUSHB_1   2         ;PUSH Bytes
#MDRP[rp0,rnd,white] 2          ;Move Direct Relative Point
#                           #--- PUSHB_1   6         ;PUSH Bytes
#SHP[rp2]        6          ;SHift Point using reference point
#                           #--- PUSHB_5   1 12 0 7 4 ;PUSH Bytes
#CALL            4 7 0 12 1 ;CALL function
#                           #--- PUSHB_1   8         ;PUSH Bytes
#SHP[rp2]        8          ;SHift Point using reference point
#                           #--- PUSHB_5   1 12 0 7 4 ;PUSH Bytes
#CALL            4 7 0 12 1 ;CALL function
#                           #--- PUSHB_2   13 1      ;PUSH Bytes
#CALL            1 13       ;CALL function
#                           #--- PUSHB_2   1 2       ;PUSH Bytes
#SRP1            2          ;Set Reference Point 1
#SRP2            1          ;Set Reference Point 2
#                           #--- PUSHB_2   4 10      ;PUSH Bytes
#IP              10         ;Interpolate Point
#IP              4          ;Interpolate Point
u_x1(12, 4,'ecstemw',11, 13)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'J': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   4 1 0     ;PUSH Bytes
CALL            0 1 4      ;CALL function
                           #--- PUSHB_2   11 6      ;PUSH Bytes
MIRP[min,black] estemtc 11 ;Move Indirect Relative Point
                           #--- PUSHB_3   11 4 10   ;PUSH Bytes
CALL            10 4 11    ;CALL function
                           #--- PUSHB_4   64 11 7 9 ;PUSH Bytes
CALL            9 7 11 64  ;CALL function
                           #--- PUSHB_3   17 5 0    ;PUSH Bytes
CALL            0 5 17     ;CALL function
                           #--- PUSHB_2   16 9      ;PUSH Bytes
MIRP[min,black] estemt 16  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   18        ;PUSH Bytes
#MDAP[rnd]       18         ;Move Direct Absolute Point
#                           #--- PUSHB_1   7         ;PUSH Bytes
#MDRP[rp0,rnd,white] 7          ;Move Direct Relative Point
#                           #--- PUSHB_2   8 12      ;PUSH Bytes
#MIRP[min,black] ecstemw 8  ;Move Indirect Relative Point
#                           #--- PUSHB_1   8         ;PUSH Bytes
#SRP0            8          ;Set Reference Point 0
#                           #--- PUSHB_2   14 1      ;PUSH Bytes
#CALL            1 14       ;CALL function
#                           #--- PUSHB_2   1 12      ;PUSH Bytes
#MIRP[min,black] ecstemw 1  ;Move Indirect Relative Point
#                           #--- PUSHB_3   14 1 10   ;PUSH Bytes
#CALL            10 1 14    ;CALL function
#                           #--- PUSHB_4   64 14 16 9 ;PUSH Bytes
#CALL            9 16 14 64 ;CALL function
#                           #--- PUSHB_2   19 1      ;PUSH Bytes
#CALL            1 19       ;CALL function
#                           #--- PUSHB_2   14 8      ;PUSH Bytes
#SRP1            8          ;Set Reference Point 1
#SRP2            14         ;Set Reference Point 2
#                           #--- PUSHB_1   4         ;PUSH Bytes
#IP              4          ;Interpolate Point
u_x2(18, 7,'ecstemw',8, 14,'ecstemw',1, 19)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'K': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   5 1 0     ;PUSH Bytes
CALL            0 1 5      ;CALL function
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_3   6 5 0     ;PUSH Bytes
CALL            0 5 6      ;CALL function
                           #--- PUSHB_1   9         ;PUSH Bytes
SHP[rp1]        9          ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   12        ;PUSH Bytes
#MDAP[rnd]       12         ;Move Direct Absolute Point
#                           #--- PUSHB_1   5         ;PUSH Bytes
#MDRP[rp0,rnd,white] 5          ;Move Direct Relative Point
#                           #--- PUSHB_2   4 12      ;PUSH Bytes
#MIRP[min,black] ecstemw 4  ;Move Indirect Relative Point
#                           #--- PUSHB_1   7         ;PUSH Bytes
#SHP[rp2]        7          ;SHift Point using reference point
#                           #--- PUSHB_2   13 1      ;PUSH Bytes
#CALL            1 13       ;CALL function
u_x2(12, 5,'ecstemw',(4,8), 1,'ecstemwc',0, 13)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   6 5       ;PUSH Bytes
SRP1            5          ;Set Reference Point 1
SRP2            6          ;Set Reference Point 2
                           #--- PUSHB_2   2 8       ;PUSH Bytes
IP              8          ;Interpolate Point
IP              2          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'L': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_2   3 6       ;PUSH Bytes
MIRP[min,black] estemtc 3  ;Move Indirect Relative Point
                           #--- PUSHB_3   1 5 0     ;PUSH Bytes
CALL            0 5 1      ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   6         ;PUSH Bytes
#MDAP[rnd]       6          ;Move Direct Absolute Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#MDRP[rp0,rnd,white] 0          ;Move Direct Relative Point
#                           #--- PUSHB_2   3 12      ;PUSH Bytes
#MIRP[min,black] ecstemw 3  ;Move Indirect Relative Point
#                           #--- PUSHB_3   3 0 10    ;PUSH Bytes
#CALL            10 0 3     ;CALL function
#                           #--- PUSHB_4   64 3 5 9  ;PUSH Bytes
#CALL            9 5 3 64   ;CALL function
#                           #--- PUSHB_2   7 1       ;PUSH Bytes
#CALL            1 7        ;CALL function
u_x1f(6, 0,'ecstemw',3, 5,7)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'M': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_2   6 9       ;PUSH Bytes
SHP[rp1]        9          ;SHift Point using reference point
SHP[rp1]        6          ;SHift Point using reference point
                           #--- PUSHB_3   1 5 0     ;PUSH Bytes
CALL            0 5 1      ;CALL function
                           #--- PUSHB_1   4         ;PUSH Bytes
SHP[rp1]        4          ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   13        ;PUSH Bytes
#MDAP[rnd]       13         ;Move Direct Absolute Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#MDRP[rp0,rnd,white] 0          ;Move Direct Relative Point
#                           #--- PUSHB_2   12 12     ;PUSH Bytes
#MIRP[min,black] ecstemw 12 ;Move Indirect Relative Point
#                           #--- PUSHB_1   12        ;PUSH Bytes
#SRP0            12         ;Set Reference Point 0
#                           #--- PUSHB_2   7 1       ;PUSH Bytes
#CALL            1 7        ;CALL function
#                           #--- PUSHB_2   6 12      ;PUSH Bytes
#MIRP[min,black] ecstemw 6  ;Move Indirect Relative Point
#                           #--- PUSHB_2   14 1      ;PUSH Bytes
#CALL            1 14       ;CALL function
#                           #--- PUSHB_2   7 12      ;PUSH Bytes
#SRP1            12         ;Set Reference Point 1
#SRP2            7          ;Set Reference Point 2
#                           #--- PUSHB_2   2 4       ;PUSH Bytes
#IP              4          ;Interpolate Point
#IP              2          ;Interpolate Point
u_x2(13, 0,'ecstemw',(12,2), (7,4),'ecstemw',6, 14)
srp1    12
srp2    7
ip  3
ip  10
ip  9
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   1 0       ;PUSH Bytes
SRP1            0          ;Set Reference Point 1
SRP2            1          ;Set Reference Point 2
                           #--- PUSHB_3   3 8 11    ;PUSH Bytes
IP              11         ;Interpolate Point
IP              8          ;Interpolate Point
IP              3          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'N': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_1   6         ;PUSH Bytes
SHP[rp1]        6          ;SHift Point using reference point
                           #--- PUSHB_3   1 5 0     ;PUSH Bytes
CALL            0 5 1      ;CALL function
                           #--- PUSHB_1   4         ;PUSH Bytes
SHP[rp1]        4          ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   10        ;PUSH Bytes
#MDAP[rnd]       10         ;Move Direct Absolute Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#MDRP[rp0,rnd,white] 0          ;Move Direct Relative Point
#                           #--- PUSHB_2   9 12      ;PUSH Bytes
#MIRP[min,black] ecstemw 9  ;Move Indirect Relative Point
#                           #--- PUSHB_1   9         ;PUSH Bytes
#SRP0            9          ;Set Reference Point 0
#                           #--- PUSHB_2   3 1       ;PUSH Bytes
#CALL            1 3        ;CALL function
#                           #--- PUSHB_2   6 12      ;PUSH Bytes
#MIRP[min,black] ecstemw 6  ;Move Indirect Relative Point
#                           #--- PUSHB_2   11 1      ;PUSH Bytes
#CALL            1 11       ;CALL function
#                           #--- PUSHB_2   9 0       ;PUSH Bytes
#SRP1            0          ;Set Reference Point 1
#SRP2            9          ;Set Reference Point 2
#                           #--- PUSHB_1   2         ;PUSH Bytes
#IP              2          ;Interpolate Point
#                           #--- PUSHB_1   3         ;PUSH Bytes
#SRP1            3          ;Set Reference Point 1
#                           #--- PUSHB_1   7         ;PUSH Bytes
#IP              7          ;Interpolate Point
u_x2(10, 0,'ecstemw',(9,2), (3,7),'ecstemw',6, 11)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   1 0       ;PUSH Bytes
SRP1            0          ;Set Reference Point 1
SRP2            1          ;Set Reference Point 2
                           #--- PUSHB_2   3 8       ;PUSH Bytes
IP              8          ;Interpolate Point
IP              3          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'NULL': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   7 1 0     ;PUSH Bytes
CALL            0 1 7      ;CALL function
                           #--- PUSHB_2   8 9       ;PUSH Bytes
MIRP[min,black] estemt 8   ;Move Indirect Relative Point
                           #--- PUSHB_3   3 5 0     ;PUSH Bytes
CALL            0 5 3      ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   10        ;PUSH Bytes
MDAP[rnd]       10         ;Move Direct Absolute Point
                           #--- PUSHB_1   7         ;PUSH Bytes
MDRP[rp0,rnd,white] 7          ;Move Direct Relative Point
                           #--- PUSHB_1   2         ;PUSH Bytes
SHP[rp2]        2          ;SHift Point using reference point
                           #--- PUSHB_2   6 10      ;PUSH Bytes
MIRP[min,black] estemw 6   ;Move Indirect Relative Point
                           #--- PUSHB_1   4         ;PUSH Bytes
SHP[rp2]        4          ;SHift Point using reference point
                           #--- PUSHB_2   5 10      ;PUSH Bytes
MIRP[min,black] estemw 5   ;Move Indirect Relative Point
                           #--- PUSHB_2   11 1      ;PUSH Bytes
CALL            1 11       ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   3 8       ;PUSH Bytes
SRP1            8          ;Set Reference Point 1
SRP2            3          ;Set Reference Point 2
                           #--- PUSHB_1   0         ;PUSH Bytes
IP              0          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'O': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   9 1 0     ;PUSH Bytes
CALL            0 1 9      ;CALL function
                           #--- PUSHB_2   15 6      ;PUSH Bytes
MIRP[min,black] estemtc 15 ;Move Indirect Relative Point
                           #--- PUSHB_3   3 5 0     ;PUSH Bytes
CALL            0 5 3      ;CALL function
                           #--- PUSHB_2   21 6      ;PUSH Bytes
MIRP[min,black] estemtc 21 ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   24        ;PUSH Bytes
#MDAP[rnd]       24         ;Move Direct Absolute Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#MDRP[rp0,rnd,white] 0          ;Move Direct Relative Point
#                           #--- PUSHB_2   12 12     ;PUSH Bytes
#MIRP[min,black] ecstemw 12 ;Move Indirect Relative Point
#                           #--- PUSHB_1   12        ;PUSH Bytes
#SRP0            12         ;Set Reference Point 0
#                           #--- PUSHB_2   18 1      ;PUSH Bytes
#CALL            1 18       ;CALL function
#                           #--- PUSHB_2   6 12      ;PUSH Bytes
#MIRP[min,black] ecstemw 6  ;Move Indirect Relative Point
#                           #--- PUSHB_2   25 1      ;PUSH Bytes
#CALL            1 25       ;CALL function
#                           #--- PUSHB_2   18 12     ;PUSH Bytes
#SRP1            12         ;Set Reference Point 1
#SRP2            18         ;Set Reference Point 2
#                           #--- PUSHB_1   3         ;PUSH Bytes
#IP              3          ;Interpolate Point
u_x2(24, 0,'ecstemwc',12, 18,'ecstemwc',6, 25)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   21 15     ;PUSH Bytes
SRP1            15         ;Set Reference Point 1
SRP2            21         ;Set Reference Point 2
                           #--- PUSHB_2   6 0       ;PUSH Bytes
IP              0          ;Interpolate Point
IP              6          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'P': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_3   1 5 0     ;PUSH Bytes
CALL            0 5 1      ;CALL function
                           #--- PUSHB_2   19 6      ;PUSH Bytes
MIRP[min,black] estemtc 19 ;Move Indirect Relative Point
                           #--- PUSHB_5   9 11 0 1 13 ;PUSH Bytes
CALL            13 1 0 11 9 ;CALL function
                           #--- PUSHB_2   9 6       ;PUSH Bytes
MIRP[min,black] estemtc 9  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   20        ;PUSH Bytes
#MDAP[rnd]       20         ;Move Direct Absolute Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#MDRP[rp0,rnd,white] 0          ;Move Direct Relative Point
#                           #--- PUSHB_2   10 12     ;PUSH Bytes
#MIRP[min,black] ecstemw 10 ;Move Indirect Relative Point
#                           #--- PUSHB_1   11        ;PUSH Bytes
#SHP[rp2]        11         ;SHift Point using reference point
#                           #--- PUSHB_1   10        ;PUSH Bytes
#SRP0            10         ;Set Reference Point 0
#                           #--- PUSHB_2   15 1      ;PUSH Bytes
#CALL            1 15       ;CALL function
#                           #--- PUSHB_2   5 12      ;PUSH Bytes
#MIRP[min,black] ecstemw 5  ;Move Indirect Relative Point
#                           #--- PUSHB_2   21 1      ;PUSH Bytes
#CALL            1 21       ;CALL function
u_x2(20, 0,'ecstemw',(10,11), 15,'ecstemwc',5, 21)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   19 11     ;PUSH Bytes
SRP1            11         ;Set Reference Point 1
SRP2            19         ;Set Reference Point 2
                           #--- PUSHB_1   5         ;PUSH Bytes
IP              5          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'Q': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_1   19        ;PUSH Bytes
SHP[rp1]        19         ;SHift Point using reference point
                           #--- PUSHB_2   42 6      ;PUSH Bytes
MIRP[min,black] estemtc 42 ;Move Indirect Relative Point
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_2   14 9      ;PUSH Bytes
MIRP[min,black] estemt 14  ;Move Indirect Relative Point
                           #--- PUSHB_3   6 5 0     ;PUSH Bytes
CALL            0 5 6      ;CALL function
                           #--- PUSHB_2   30 6      ;PUSH Bytes
MIRP[min,black] estemtc 30 ;Move Indirect Relative Point
                           #--- PUSHB_5   47 39 0 6 13 ;PUSH Bytes
CALL            13 6 0 39 47 ;CALL function
                           #--- PUSHB_2   47 9      ;PUSH Bytes
MIRP[min,black] estemt 47  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   52        ;PUSH Bytes
#MDAP[rnd]       52         ;Move Direct Absolute Point
#                           #--- PUSHB_1   3         ;PUSH Bytes
#MDRP[rp0,rnd,white] 3          ;Move Direct Relative Point
#                           #--- PUSHB_2   33 12     ;PUSH Bytes
#MIRP[min,black] ecstemw 33 ;Move Indirect Relative Point
#                           #--- PUSHB_1   33        ;PUSH Bytes
#SRP0            33         ;Set Reference Point 0
#                           #--- PUSHB_2   27 1      ;PUSH Bytes
#CALL            1 27       ;CALL function
#                           #--- PUSHB_2   9 12      ;PUSH Bytes
#MIRP[min,black] ecstemw 9  ;Move Indirect Relative Point
#                           #--- PUSHB_2   53 1      ;PUSH Bytes
#CALL            1 53       ;CALL function
#                           #--- PUSHB_2   27 33     ;PUSH Bytes
#SRP1            33         ;Set Reference Point 1
#SRP2            27         ;Set Reference Point 2
#                           #--- PUSHB_5   6 21 0 45 50 ;PUSH Bytes
#                           #--- DEPTH     #5        ;DEPTH of the stack
#SLOOP           5          ;Set LOOP variable
#IP              50 45 0 21 6 ;Interpolate Point
#                           #--- PUSHB_1   9         ;PUSH Bytes
#SRP1            9          ;Set Reference Point 1
#                           #--- PUSHB_3   12 14 19  ;PUSH Bytes
#IP              19         ;Interpolate Point
#IP              14         ;Interpolate Point
#IP              12         ;Interpolate Point
u_x2(52, 3,'ecstemwc',33, 27,'ecstemwc',9, 53)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   14 0      ;PUSH Bytes
SRP1            0          ;Set Reference Point 1
SRP2            14         ;Set Reference Point 2
                           #--- PUSHB_2   17 21     ;PUSH Bytes
IP              21         ;Interpolate Point
IP              17         ;Interpolate Point
                           #--- PUSHB_1   42        ;PUSH Bytes
SRP1            42         ;Set Reference Point 1
                           #--- PUSHB_1   12        ;PUSH Bytes
IP              12         ;Interpolate Point
                           #--- PUSHB_1   47        ;PUSH Bytes
SRP2            47         ;Set Reference Point 2
                           #--- PUSHB_2   16 36     ;PUSH Bytes
IP              36         ;Interpolate Point
IP              16         ;Interpolate Point
                           #--- PUSHB_1   39        ;PUSH Bytes
SRP1            39         ;Set Reference Point 1
                           #--- PUSHB_1   24        ;PUSH Bytes
IP              24         ;Interpolate Point
                           #--- PUSHB_1   30        ;PUSH Bytes
SRP2            30         ;Set Reference Point 2
                           #--- PUSHB_4   9 27 3 33 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              33 3 27 9  ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'R': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   3 1 0     ;PUSH Bytes
CALL            0 1 3      ;CALL function
                           #--- PUSHB_1   12        ;PUSH Bytes
SHP[rp1]        12         ;SHift Point using reference point
                           #--- PUSHB_3   4 5 0     ;PUSH Bytes
CALL            0 5 4      ;CALL function
                           #--- PUSHB_2   22 6      ;PUSH Bytes
MIRP[min,black] estemtc 22 ;Move Indirect Relative Point
                           #--- PUSHB_5   1 14 3 4 13 ;PUSH Bytes
CALL            13 4 3 14 1 ;CALL function
                           #--- PUSHB_2   1 6       ;PUSH Bytes
MIRP[min,black] estemtc 1  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   23        ;PUSH Bytes
#MDAP[rnd]       23         ;Move Direct Absolute Point
#                           #--- PUSHB_1   3         ;PUSH Bytes
#MDRP[rp0,rnd,white] 3          ;Move Direct Relative Point
#                           #--- PUSHB_2   2 12      ;PUSH Bytes
#MIRP[min,black] ecstemw 2  ;Move Indirect Relative Point
#                           #--- PUSHB_1   14        ;PUSH Bytes
#SHP[rp2]        14         ;SHift Point using reference point
#                           #--- PUSHB_1   2         ;PUSH Bytes
#SRP0            2          ;Set Reference Point 0
#                           #--- PUSHB_2   18 1      ;PUSH Bytes
#CALL            1 18       ;CALL function
#                           #--- PUSHB_2   8 12      ;PUSH Bytes
#MIRP[min,black] ecstemw 8  ;Move Indirect Relative Point
#                           #--- PUSHB_2   24 1      ;PUSH Bytes
#CALL            1 24       ;CALL function
#                           #--- PUSHB_2   18 2      ;PUSH Bytes
#SRP1            2          ;Set Reference Point 1
#SRP2            18         ;Set Reference Point 2
#                           #--- PUSHB_2   0 11      ;PUSH Bytes
#IP              11         ;Interpolate Point
#IP              0          ;Interpolate Point
#                           #--- PUSHB_1   8         ;PUSH Bytes
#SRP1            8          ;Set Reference Point 1
#                           #--- PUSHB_1   13        ;PUSH Bytes
#IP              13         ;Interpolate Point
u_x2(23, 3,'ecstemw',(2,14), 18,'ecstemwc',8, 24)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   14 1      ;PUSH Bytes
SRP1            1          ;Set Reference Point 1
SRP2            14         ;Set Reference Point 2
                           #--- PUSHB_1   11        ;PUSH Bytes
IP              11         ;Interpolate Point
                           #--- PUSHB_1   22        ;PUSH Bytes
SRP1            22         ;Set Reference Point 1
                           #--- PUSHB_1   8         ;PUSH Bytes
IP              8          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'S': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   37 1 0    ;PUSH Bytes
CALL            0 1 37     ;CALL function
                           #--- PUSHB_2   4 6       ;PUSH Bytes
MIRP[min,black] estemtc 4  ;Move Indirect Relative Point
                           #--- PUSHB_3   4 37 10   ;PUSH Bytes
CALL            10 37 4    ;CALL function
                           #--- PUSHB_4   64 4 0 9  ;PUSH Bytes
CALL            9 0 4 64   ;CALL function
                           #--- PUSHB_3   17 5 0    ;PUSH Bytes
CALL            0 5 17     ;CALL function
                           #--- PUSHB_2   24 6      ;PUSH Bytes
MIRP[min,black] estemtc 24 ;Move Indirect Relative Point
                           #--- PUSHB_3   24 17 10  ;PUSH Bytes
CALL            10 17 24   ;CALL function
                           #--- PUSHB_4   64 24 21 9 ;PUSH Bytes
CALL            9 21 24 64 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   40        ;PUSH Bytes
#MDAP[rnd]       40         ;Move Direct Absolute Point
#                           #--- PUSHB_1   14        ;PUSH Bytes
#MDRP[rp0,rnd,white] 14         ;Move Direct Relative Point
#                           #--- PUSHB_2   27 12     ;PUSH Bytes
#MIRP[min,black] ecstemw 27 ;Move Indirect Relative Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#DUP             0          ;DUPlicate top stack element
#MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
#SRP1            &_DUP_2    ;Set Reference Point 1
#                           #--- PUSHB_2   1 12      ;PUSH Bytes
#MIRP[min,black] ecstemw 1  ;Move Indirect Relative Point
#                           #--- PUSHB_1   27        ;PUSH Bytes
#SRP0            27         ;Set Reference Point 0
#                           #--- PUSHB_2   7 1       ;PUSH Bytes
#CALL            1 7        ;CALL function
#                           #--- PUSHB_2   34 12     ;PUSH Bytes
#MIRP[min,black] ecstemw 34 ;Move Indirect Relative Point
#                           #--- PUSHB_1   21        ;PUSH Bytes
#DUP             21         ;DUPlicate top stack element
#MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
#SRP1            &_DUP_2    ;Set Reference Point 1
#                           #--- PUSHB_2   20 12     ;PUSH Bytes
#MIRP[min,black] ecstemw 20 ;Move Indirect Relative Point
#                           #--- PUSHB_2   41 1      ;PUSH Bytes
#CALL            1 41       ;CALL function
#                           #--- PUSHB_1   54        ;PUSH Bytes
#SMD             54         ;Set Minimum Distance
#                           #--- PUSHB_2   11 10     ;PUSH Bytes
#SDPVTL[orthog]  10 11      ;Set Dual Projection Vector To Line
#                           #--- PUSHB_1   11        ;PUSH Bytes
#MDAP[no-rnd]    11         ;Move Direct Absolute Point
#                           #--- PUSHB_1   10        ;PUSH Bytes
#MDRP[grey]      10         ;Move Direct Relative Point
#                           #--- PUSHB_2   30 14     ;PUSH Bytes
#MIRP[rp0,min,black] cvt_14 30  ;Move Indirect Relative Point
#                           #--- PUSHB_1   31        ;PUSH Bytes
#MDRP[grey]      31         ;Move Direct Relative Point
#SPVTCA[x-axis]             ;Set Projection Vector To Coordinate Axis
#SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_4   10 11 30 31 ;PUSH Bytes
#MDAP[no-rnd]    31         ;Move Direct Absolute Point
#MDAP[no-rnd]    30         ;Move Direct Absolute Point
#MDAP[no-rnd]    11         ;Move Direct Absolute Point
#MDAP[no-rnd]    10         ;Move Direct Absolute Point
#SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_4   10 11 30 31 ;PUSH Bytes
#MDAP[no-rnd]    31         ;Move Direct Absolute Point
#MDAP[no-rnd]    30         ;Move Direct Absolute Point
#MDAP[no-rnd]    11         ;Move Direct Absolute Point
#MDAP[no-rnd]    10         ;Move Direct Absolute Point
#                           #--- PUSHB_1   64        ;PUSH Bytes
#SMD             64         ;Set Minimum Distance
#                           #--- PUSHB_2   21 27     ;PUSH Bytes
#SRP1            27         ;Set Reference Point 1
#SRP2            21         ;Set Reference Point 2
#                           #--- PUSHB_3   4 17 37   ;PUSH Bytes
#IP              37         ;Interpolate Point
#IP              17         ;Interpolate Point
#IP              4          ;Interpolate Point
u_x2(40, 0,'ecstemw',1, 7,'ecstemwc',34, 41)
srp0    0
mdrp[rp0,rnd,grey]  14
mirp[min,black]     ecstemw 27
srp0    7
mdrp[rp0,rnd,grey] 21
mirp[min,black]     ecstemw 20
srp1    27
srp2    34
ip  30
ip  31
srp1    14
srp2    7
ip  11
ip  10
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_2   24 4      ;PUSH Bytes
#SRP1            4          ;Set Reference Point 1
#SRP2            24         ;Set Reference Point 2
#                           #--- PUSHB_2   14 34     ;PUSH Bytes
#IP              34         ;Interpolate Point
#IP              14         ;Interpolate Point
srp1    17
srp2    4
ip  31
srp0    31
mirp[min,black] ecstemt 10
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'T': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_3   3 5 0     ;PUSH Bytes
CALL            0 5 3      ;CALL function
                           #--- PUSHB_2   2 6       ;PUSH Bytes
MIRP[min,black] estemtc 2  ;Move Indirect Relative Point
                           #--- PUSHB_1   5         ;PUSH Bytes
SHP[rp2]        5          ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   8         ;PUSH Bytes
#MDAP[rnd]       8          ;Move Direct Absolute Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#MDRP[rp0,rnd,white] 0          ;Move Direct Relative Point
#                           #--- PUSHB_2   7 12      ;PUSH Bytes
#MIRP[min,black] ecstemw 7  ;Move Indirect Relative Point
#                           #--- PUSHB_3   7 0 10    ;PUSH Bytes
#CALL            10 0 7     ;CALL function
#                           #--- PUSHB_4   64 7 5 9  ;PUSH Bytes
#CALL            9 5 7 64   ;CALL function
#                           #--- PUSHB_3   0 7 10    ;PUSH Bytes
#CALL            10 7 0     ;CALL function
#                           #--- PUSHB_4   64 0 2 9  ;PUSH Bytes
#CALL            9 2 0 64   ;CALL function
#                           #--- PUSHB_2   9 1       ;PUSH Bytes
#CALL            1 9        ;CALL function
###u_x1f(8, 0,'ecstemw',7, 5,9)
mdap[rnd]   9
mdrp[min,rnd,white] 5
srp1    8
srp2    5
ip      0
mdap[rnd]   0
mirp[min,black] ecstemw 7
srp1    8
srp2    0
ip  2
mdap[rnd]   2
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'U': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   5 1 0     ;PUSH Bytes
CALL            0 1 5      ;CALL function
                           #--- PUSHB_2   14 6      ;PUSH Bytes
MIRP[min,black] estemtc 14 ;Move Indirect Relative Point
                           #--- PUSHB_3   9 5 0     ;PUSH Bytes
CALL            0 5 9      ;CALL function
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp1]        0          ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   18        ;PUSH Bytes
#MDAP[rnd]       18         ;Move Direct Absolute Point
#                           #--- PUSHB_1   8         ;PUSH Bytes
#MDRP[rp0,rnd,white] 8          ;Move Direct Relative Point
#                           #--- PUSHB_2   11 12     ;PUSH Bytes
#MIRP[min,black] ecstemw 11 ;Move Indirect Relative Point
#                           #--- PUSHB_1   11        ;PUSH Bytes
#SRP0            11         ;Set Reference Point 0
#                           #--- PUSHB_2   17 1      ;PUSH Bytes
#CALL            1 17       ;CALL function
#                           #--- PUSHB_2   2 12      ;PUSH Bytes
#MIRP[min,black] ecstemw 2  ;Move Indirect Relative Point
#                           #--- PUSHB_2   19 1      ;PUSH Bytes
#CALL            1 19       ;CALL function
#                           #--- PUSHB_2   17 11     ;PUSH Bytes
#SRP1            11         ;Set Reference Point 1
#SRP2            17         ;Set Reference Point 2
#                           #--- PUSHB_1   5         ;PUSH Bytes
#IP              5          ;Interpolate Point
u_x2(18, 8,'ecstemw',11, 17,'ecstemw',2, 19)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'V': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_3   1 5 0     ;PUSH Bytes
CALL            0 5 1      ;CALL function
                           #--- PUSHB_1   4         ;PUSH Bytes
SHP[rp1]        4          ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   7         ;PUSH Bytes
#MDAP[rnd]       7          ;Move Direct Absolute Point
#                           #--- PUSHB_2   8 1       ;PUSH Bytes
#CALL            1 8        ;CALL function
u_x2(7,1,'ecstemwc',2, 4,'ecstemwc',5, 8)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   1 0       ;PUSH Bytes
SRP1            0          ;Set Reference Point 1
SRP2            1          ;Set Reference Point 2
                           #--- PUSHB_1   3         ;PUSH Bytes
IP              3          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'W': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_2   10 12     ;PUSH Bytes
SHP[rp1]        12         ;SHift Point using reference point
SHP[rp1]        10         ;SHift Point using reference point
                           #--- PUSHB_3   1 5 0     ;PUSH Bytes
CALL            0 5 1      ;CALL function
                           #--- PUSHB_3   4 5 7     ;PUSH Bytes
SHP[rp1]        7          ;SHift Point using reference point
SHP[rp1]        5          ;SHift Point using reference point
SHP[rp1]        4          ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   13        ;PUSH Bytes
#MDAP[rnd]       13         ;Move Direct Absolute Point
#                           #--- PUSHB_2   14 1      ;PUSH Bytes
#CALL            1 14       ;CALL function
#                           #--- PUSHB_1   54        ;PUSH Bytes
#SMD             54         ;Set Minimum Distance
#                           #--- PUSHB_2   3 4       ;PUSH Bytes
#SDPVTL[orthog]  4 3        ;Set Dual Projection Vector To Line
#                           #--- PUSHB_1   4         ;PUSH Bytes
#MDAP[no-rnd]    4          ;Move Direct Absolute Point
#SFVTCA[y-axis]             ;Set Freedom Vector To Coordinate Axis
#                           #--- PUSHB_1   3         ;PUSH Bytes
#MDRP[grey]      3          ;Move Direct Relative Point
#                           #--- PUSHB_2   11 15     ;PUSH Bytes
#MIRP[rp0,min,black] cvt_15 11  ;Move Indirect Relative Point
#SFVTCA[x-axis]             ;Set Freedom Vector To Coordinate Axis
#                           #--- PUSHB_1   12        ;PUSH Bytes
#MDRP[grey]      12         ;Move Direct Relative Point
#                           #--- PUSHB_2   11 10     ;PUSH Bytes
#SDPVTL[orthog]  10 11      ;Set Dual Projection Vector To Line
#                           #--- PUSHB_1   10        ;PUSH Bytes
#MDAP[no-rnd]    10         ;Move Direct Absolute Point
#                           #--- PUSHB_2   12 11     ;PUSH Bytes
#SFVTL[parallel] 11 12      ;Set Freedom Vector To Line
#                           #--- PUSHB_1   11        ;PUSH Bytes
#MDRP[grey]      11         ;Move Direct Relative Point
#SFVTCA[x-axis]             ;Set Freedom Vector To Coordinate Axis
#                           #--- PUSHB_2   6 15      ;PUSH Bytes
#MIRP[rp0,min,black] cvt_15 6   ;Move Indirect Relative Point
#                           #--- PUSHB_1   5         ;PUSH Bytes
#MDRP[grey]      5          ;Move Direct Relative Point
#SPVTCA[x-axis]             ;Set Projection Vector To Coordinate Axis
#SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_3   3 6 11    ;PUSH Bytes
#MDAP[no-rnd]    11         ;Move Direct Absolute Point
#MDAP[no-rnd]    6          ;Move Direct Absolute Point
#MDAP[no-rnd]    3          ;Move Direct Absolute Point
#SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_7   3 4 5 6 10 11 12 ;PUSH Bytes
#MDAP[no-rnd]    12         ;Move Direct Absolute Point
#MDAP[no-rnd]    11         ;Move Direct Absolute Point
#MDAP[no-rnd]    10         ;Move Direct Absolute Point
#MDAP[no-rnd]    6          ;Move Direct Absolute Point
#MDAP[no-rnd]    5          ;Move Direct Absolute Point
#MDAP[no-rnd]    4          ;Move Direct Absolute Point
#MDAP[no-rnd]    3          ;Move Direct Absolute Point
#                           #--- PUSHB_1   64        ;PUSH Bytes
#SMD             64         ;Set Minimum Distance
u_x2(13, 1,'ecstemwc',2, 7,'ecstemwc',8, 14)
srp1    2
srp2    7
sloop   9
ip  3 4 5 6 9 10 11 12 0
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'X': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   4 1 0     ;PUSH Bytes
CALL            0 1 4      ;CALL function
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_3   6 5 0     ;PUSH Bytes
CALL            0 5 6      ;CALL function
                           #--- PUSHB_1   9         ;PUSH Bytes
SHP[rp1]        9          ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   12        ;PUSH Bytes
#MDAP[rnd]       12         ;Move Direct Absolute Point
#                           #--- PUSHB_2   13 1      ;PUSH Bytes
#CALL            1 13       ;CALL function
u_x2(12, 4,'ecstemwc',3, 1,'ecstemwc',0, 13)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   6 4       ;PUSH Bytes
SRP1            4          ;Set Reference Point 1
SRP2            6          ;Set Reference Point 2
                           #--- PUSHB_2   2 8       ;PUSH Bytes
IP              8          ;Interpolate Point
IP              2          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'Y': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_3   2 5 0     ;PUSH Bytes
CALL            0 5 2      ;CALL function
                           #--- PUSHB_1   5         ;PUSH Bytes
SHP[rp1]        5          ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   9         ;PUSH Bytes
#MDAP[rnd]       9          ;Move Direct Absolute Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#MDRP[rp0,rnd,white] 0          ;Move Direct Relative Point
#                           #--- PUSHB_2   8 12      ;PUSH Bytes
#MIRP[min,black] ecstemw 8  ;Move Indirect Relative Point
#                           #--- PUSHB_2   10 1      ;PUSH Bytes
#CALL            1 10       ;CALL function
#                           #--- PUSHB_2   8 0       ;PUSH Bytes
#SRP1            0          ;Set Reference Point 1
#SRP2            8          ;Set Reference Point 2
#                           #--- PUSHB_1   4         ;PUSH Bytes
#IP              4          ;Interpolate Point
u_x3(9, 2,'ecstemwc',3, 0,'ecstemw',8, 5,'ecstemwc',6, 10)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   2 0       ;PUSH Bytes
SRP1            0          ;Set Reference Point 1
SRP2            2          ;Set Reference Point 2
                           #--- PUSHB_1   4         ;PUSH Bytes
IP              4          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'Z': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_2   7 6       ;PUSH Bytes
MIRP[min,black] estemtc 7  ;Move Indirect Relative Point
                           #--- PUSHB_3   4 5 0     ;PUSH Bytes
CALL            0 5 4      ;CALL function
                           #--- PUSHB_2   3 6       ;PUSH Bytes
MIRP[min,black] estemtc 3  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   10        ;PUSH Bytes
#MDAP[rnd]       10         ;Move Direct Absolute Point
#                           #--- PUSHB_2   11 1      ;PUSH Bytes
#CALL            1 11       ;CALL function
u_x2(10, 1,'ecstemwc',7, 2,'estemwc',6, 11)
srp0    1
mdrp[grey]  3
srp0    6
mdrp[grey]  9
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   3 7       ;PUSH Bytes
SRP1            7          ;Set Reference Point 1
SRP2            3          ;Set Reference Point 2
                           #--- PUSHB_2   1 6       ;PUSH Bytes
IP              6          ;Interpolate Point
IP              1          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'a': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_3   7 1 0     ;PUSH Bytes
CALL            0 1 7      ;CALL function
                           #--- PUSHB_2   43 9      ;PUSH Bytes
MIRP[min,black] estemt 43  ;Move Indirect Relative Point
                           #--- PUSHB_3   27 3 0    ;PUSH Bytes
CALL            0 3 27     ;CALL function
                           #--- PUSHB_2   20 9      ;PUSH Bytes
MIRP[min,black] estemt 20  ;Move Indirect Relative Point
                           #--- PUSHB_5   16 34 7 27 13 ;PUSH Bytes
CALL            13 27 7 34 16 ;CALL function
                           #--- PUSHB_2   16 9      ;PUSH Bytes
MIRP[min,black] estemt 16  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   47        ;PUSH Bytes
#MDAP[rnd]       47         ;Move Direct Absolute Point
#                           #--- PUSHB_1   10        ;PUSH Bytes
#MDRP[rp0,rnd,white] 10         ;Move Direct Relative Point
#                           #--- PUSHB_2   40 12     ;PUSH Bytes
#MIRP[min,black] ecstemw 40 ;Move Indirect Relative Point
#                           #--- PUSHB_1   40        ;PUSH Bytes
#SRP0            40         ;Set Reference Point 0
#                           #--- PUSHB_2   46 1      ;PUSH Bytes
#CALL            1 46       ;CALL function
#                           #--- PUSHB_1   16        ;PUSH Bytes
#SHP[rp2]        16         ;SHift Point using reference point
#                           #--- PUSHB_2   31 10     ;PUSH Bytes
#MIRP[min,black] estemw 31  ;Move Indirect Relative Point
#                           #--- PUSHB_1   31        ;PUSH Bytes
#SRP0            31         ;Set Reference Point 0
#                           #--- PUSHB_2   4 10      ;PUSH Bytes
#MIRP[min,black] estemw 4   ;Move Indirect Relative Point
#                           #--- PUSHB_1   4         ;PUSH Bytes
#MDAP[rnd]       4          ;Move Direct Absolute Point
#                           #--- PUSHB_2   48 1      ;PUSH Bytes
#CALL            1 48       ;CALL function
#                           #--- PUSHB_1   54        ;PUSH Bytes
#SMD             54         ;Set Minimum Distance
#                           #--- PUSHB_2   13 15     ;PUSH Bytes
#SDPVTL[orthog]  15 13      ;Set Dual Projection Vector To Line
#                           #--- PUSHB_1   13        ;PUSH Bytes
#MDAP[no-rnd]    13         ;Move Direct Absolute Point
#                           #--- PUSHB_1   15        ;PUSH Bytes
#MDRP[grey]      15         ;Move Direct Relative Point
#                           #--- PUSHB_2   37 16     ;PUSH Bytes
#MIRP[rp0,min,black] cvt_16 37  ;Move Indirect Relative Point
#                           #--- PUSHB_1   36        ;PUSH Bytes
#MDRP[grey]      36         ;Move Direct Relative Point
#                           #--- PUSHB_1   13        ;PUSH Bytes
#SRP0            13         ;Set Reference Point 0
#                           #--- PUSHB_4   14 13 15 19 ;PUSH Bytes
#CALL            19 15 13 14 ;CALL function
#                           #--- PUSHB_3   14 13 15  ;PUSH Bytes
#DUP             15         ;DUPlicate top stack element
#ROLL            &_DUP_1 &_DUP_2 13 ;ROLL the top three stack elements
#DUP             &_ROLL_1   ;DUPlicate top stack element
#ROLL            &_DUP_1 &_DUP_2 &_ROLL_2 ;ROLL the top three stack elements
#SWAP            &_ROLL_1 &_ROLL_2 ;SWAP the top two elements on the stack
#SPVTL[parallel] &_SWAP_1 &_SWAP_2 ;Set Projection Vector To Line
#SFVTPV                     ;Set Freedom Vector To Projection Vector
#SRP1            &_ROLL_3   ;Set Reference Point 1
#SRP2            &_ROLL_3   ;Set Reference Point 2
#IP              14         ;Interpolate Point
u_x2(47,10,'estemwc',40, (46,16),'estemw',31,48)
srp0    10
mdrp[rp0,rnd,grey] 24
mirp[min,black] estemw 23
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_4   13 14 36 37 ;PUSH Bytes
MDAP[no-rnd]    37         ;Move Direct Absolute Point
MDAP[no-rnd]    36         ;Move Direct Absolute Point
MDAP[no-rnd]    14         ;Move Direct Absolute Point
MDAP[no-rnd]    13         ;Move Direct Absolute Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_4   13 14 36 37 ;PUSH Bytes
MDAP[no-rnd]    37         ;Move Direct Absolute Point
MDAP[no-rnd]    36         ;Move Direct Absolute Point
MDAP[no-rnd]    14         ;Move Direct Absolute Point
MDAP[no-rnd]    13         ;Move Direct Absolute Point
                           #--- PUSHB_1   64        ;PUSH Bytes
SMD             64         ;Set Minimum Distance
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   40 10     ;PUSH Bytes
SRP1            10         ;Set Reference Point 1
SRP2            40         ;Set Reference Point 2
                           #--- PUSHB_1   24        ;PUSH Bytes
IP              24         ;Interpolate Point
                           #--- PUSHB_1   46        ;PUSH Bytes
SRP1            46         ;Set Reference Point 1
                           #--- PUSHB_3   7 23 27   ;PUSH Bytes
IP              27         ;Interpolate Point
IP              23         ;Interpolate Point
IP              7          ;Interpolate Point
                           #--- PUSHB_2   31 4      ;PUSH Bytes
SRP1            4          ;Set Reference Point 1
SRP2            31         ;Set Reference Point 2
                           #--- PUSHB_1   1         ;PUSH Bytes
IP              1          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   43 1      ;PUSH Bytes
SRP1            1          ;Set Reference Point 1
SRP2            43         ;Set Reference Point 2
                           #--- PUSHB_1   4         ;PUSH Bytes
IP              4          ;Interpolate Point
                           #--- PUSHB_1   34        ;PUSH Bytes
SRP1            34         ;Set Reference Point 1
                           #--- PUSHB_2   31 10     ;PUSH Bytes
IP              10         ;Interpolate Point
IP              31         ;Interpolate Point
                           #--- PUSHB_2   20 16     ;PUSH Bytes
SRP1            16         ;Set Reference Point 1
SRP2            20         ;Set Reference Point 2
                           #--- PUSHB_3   23 24 30  ;PUSH Bytes
IP              30         ;Interpolate Point
IP              24         ;Interpolate Point
IP              23         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'acute': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   1         ;PUSH Bytes
MDAP[rnd]       1          ;Move Direct Absolute Point
                           #--- PUSHB_5   2 6 0 11 4 ;PUSH Bytes
CALL            4 11 0 6 2 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   4         ;PUSH Bytes
MDAP[rnd]       4          ;Move Direct Absolute Point
                           #--- PUSHB_1   1         ;PUSH Bytes
MDRP[rp0,rnd,white] 1          ;Move Direct Relative Point
                           #--- PUSHB_5   3 12 0 10 4 ;PUSH Bytes
CALL            4 10 0 12 3 ;CALL function
                           #--- PUSHB_2   5 1       ;PUSH Bytes
CALL            1 5        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'afii00208': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   1         ;PUSH Bytes
MDAP[rnd]       1          ;Move Direct Absolute Point
                           #--- PUSHB_5   2 8 0 64 4 ;PUSH Bytes
CALL            4 64 0 8 2 ;CALL function
                           #--- PUSHB_5   2 8 0 64 4 ;PUSH Bytes
CALL            4 64 0 8 2 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   4         ;PUSH Bytes
MDAP[rnd]       4          ;Move Direct Absolute Point
                           #--- PUSHB_2   5 1       ;PUSH Bytes
CALL            1 5        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'afii299': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   4 4 0     ;PUSH Bytes
CALL            0 4 4      ;CALL function
                           #--- PUSHB_5   7 7 0 24 4 ;PUSH Bytes
CALL            4 24 0 7 7 ;CALL function
                           #--- PUSHB_3   4 7 10    ;PUSH Bytes
CALL            10 7 4     ;CALL function
                           #--- PUSHB_4   64 4 6 9  ;PUSH Bytes
CALL            9 6 4 64   ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   11        ;PUSH Bytes
MDAP[rnd]       11         ;Move Direct Absolute Point
                           #--- PUSHB_1   6         ;PUSH Bytes
MDRP[rp0,rnd,white] 6          ;Move Direct Relative Point
                           #--- PUSHB_5   5 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 5 ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   7 4       ;PUSH Bytes
SRP1            4          ;Set Reference Point 1
SRP2            7          ;Set Reference Point 2
                           #--- PUSHB_1   0         ;PUSH Bytes
IP              0          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'afii300': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   3 4 0     ;PUSH Bytes
CALL            0 4 3      ;CALL function
                           #--- PUSHB_5   9 7 0 24 4 ;PUSH Bytes
CALL            4 24 0 7 9 ;CALL function
                           #--- PUSHB_3   3 9 10    ;PUSH Bytes
CALL            10 9 3     ;CALL function
                           #--- PUSHB_4   64 3 1 9  ;PUSH Bytes
CALL            9 1 3 64   ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   11        ;PUSH Bytes
MDAP[rnd]       11         ;Move Direct Absolute Point
                           #--- PUSHB_1   1         ;PUSH Bytes
MDRP[rp0,rnd,white] 1          ;Move Direct Relative Point
                           #--- PUSHB_5   0 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 0 ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   9 3       ;PUSH Bytes
SRP1            3          ;Set Reference Point 1
SRP2            9          ;Set Reference Point 2
                           #--- PUSHB_1   6         ;PUSH Bytes
IP              6          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'afii61664': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   4         ;PUSH Bytes
MDAP[rnd]       4          ;Move Direct Absolute Point
                           #--- PUSHB_1   2         ;PUSH Bytes
MDRP[rp0,rnd,white] 2          ;Move Direct Relative Point
                           #--- PUSHB_5   1 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 1 ;CALL function
                           #--- PUSHB_5   1 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 1 ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'ampersand': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_2   44 6      ;PUSH Bytes
MIRP[min,black] estemtc 44 ;Move Indirect Relative Point
                           #--- PUSHB_3   11 5 0    ;PUSH Bytes
CALL            0 5 11     ;CALL function
                           #--- PUSHB_2   39 9      ;PUSH Bytes
MIRP[min,black] estemt 39  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   54        ;PUSH Bytes
MDAP[rnd]       54         ;Move Direct Absolute Point
                           #--- PUSHB_1   3         ;PUSH Bytes
MDRP[rp0,rnd,white] 3          ;Move Direct Relative Point
                           #--- PUSHB_2   51 10     ;PUSH Bytes
MIRP[min,black] estemw 51  ;Move Indirect Relative Point
                           #--- PUSHB_4   8 51 3 8  ;PUSH Bytes
CALL            8 3 51 8   ;CALL function
                           #--- PUSHB_2   42 10     ;PUSH Bytes
MIRP[min,black] estemw 42  ;Move Indirect Relative Point
                           #--- PUSHB_1   51        ;PUSH Bytes
SRP0            51         ;Set Reference Point 0
                           #--- PUSHB_2   36 1      ;PUSH Bytes
CALL            1 36       ;CALL function
                           #--- PUSHB_2   14 10     ;PUSH Bytes
MIRP[min,black] estemw 14  ;Move Indirect Relative Point
                           #--- PUSHB_2   55 1      ;PUSH Bytes
CALL            1 55       ;CALL function
                           #--- PUSHB_2   42 51     ;PUSH Bytes
SRP1            51         ;Set Reference Point 1
SRP2            42         ;Set Reference Point 2
                           #--- PUSHB_1   6         ;PUSH Bytes
IP              6          ;Interpolate Point
                           #--- PUSHB_1   36        ;PUSH Bytes
SRP1            36         ;Set Reference Point 1
                           #--- PUSHB_5   0 11 16 44 48 ;PUSH Bytes
                           #--- DEPTH     #5        ;DEPTH of the stack
SLOOP           5          ;Set LOOP variable
IP              48 44 16 11 0 ;Interpolate Point
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP2            14         ;Set Reference Point 2
                           #--- PUSHB_3   17 31 47  ;PUSH Bytes
IP              47         ;Interpolate Point
IP              31         ;Interpolate Point
IP              17         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   44 0      ;PUSH Bytes
SRP1            0          ;Set Reference Point 1
SRP2            44         ;Set Reference Point 2
                           #--- PUSHB_2   27 31     ;PUSH Bytes
IP              31         ;Interpolate Point
IP              27         ;Interpolate Point
                           #--- PUSHB_1   39        ;PUSH Bytes
SRP1            39         ;Set Reference Point 1
                           #--- PUSHB_6   3 8 14 24 34 48 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              48 34 24 14 8 3 ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'asciicircum': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 0 0     ;PUSH Bytes
CALL            0 0 0      ;CALL function
                           #--- PUSHB_2   1 9       ;PUSH Bytes
MIRP[min,black] estemt 1   ;Move Indirect Relative Point
                           #--- PUSHB_3   0 0 0     ;PUSH Bytes
CALL            0 0 0      ;CALL function
                           #--- PUSHB_2   1 9       ;PUSH Bytes
MIRP[min,black] estemt 1   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   4         ;PUSH Bytes
MDAP[rnd]       4          ;Move Direct Absolute Point
                           #--- PUSHB_2   5 1       ;PUSH Bytes
CALL            1 5        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'asciitilde': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   21        ;PUSH Bytes
MDAP[rnd]       21         ;Move Direct Absolute Point
                           #--- PUSHB_2   4 6       ;PUSH Bytes
MIRP[min,black] estemtc 4  ;Move Indirect Relative Point
                           #--- PUSHB_1   12        ;PUSH Bytes
SHP[rp2]        12         ;SHift Point using reference point
                           #--- PUSHB_4   9 4 21 8  ;PUSH Bytes
CALL            8 21 4 9   ;CALL function
                           #--- PUSHB_2   16 6      ;PUSH Bytes
MIRP[min,black] estemtc 16 ;Move Indirect Relative Point
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp2]        0          ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   24        ;PUSH Bytes
MDAP[rnd]       24         ;Move Direct Absolute Point
                           #--- PUSHB_2   25 1      ;PUSH Bytes
CALL            1 25       ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   21 16     ;PUSH Bytes
SRP1            16         ;Set Reference Point 1
SRP2            21         ;Set Reference Point 2
                           #--- PUSHB_1   13        ;PUSH Bytes
IP              13         ;Interpolate Point
                           #--- PUSHB_2   4 9       ;PUSH Bytes
SRP1            9          ;Set Reference Point 1
SRP2            4          ;Set Reference Point 2
                           #--- PUSHB_1   1         ;PUSH Bytes
IP              1          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'asterisk': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   11        ;PUSH Bytes
MDAP[rnd]       11         ;Move Direct Absolute Point
                           #--- PUSHB_1   26        ;PUSH Bytes
SHP[rp1]        26         ;SHift Point using reference point
                           #--- PUSHB_5   12 9 0 33 4 ;PUSH Bytes
CALL            4 33 0 9 12 ;CALL function
                           #--- PUSHB_1   24        ;PUSH Bytes
SHP[rp2]        24         ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   33        ;PUSH Bytes
MDAP[rnd]       33         ;Move Direct Absolute Point
                           #--- PUSHB_1   17        ;PUSH Bytes
MDRP[rp0,rnd,white] 17         ;Move Direct Relative Point
                           #--- PUSHB_5   20 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 20 ;CALL function
                           #--- PUSHB_2   34 1      ;PUSH Bytes
CALL            1 34       ;CALL function
                           #--- PUSHB_2   20 17     ;PUSH Bytes
SRP1            17         ;Set Reference Point 1
SRP2            20         ;Set Reference Point 2
                           #--- PUSHB_1   2         ;PUSH Bytes
IP              2          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   12 11     ;PUSH Bytes
SRP1            11         ;Set Reference Point 1
SRP2            12         ;Set Reference Point 2
                           #--- PUSHB_2   15 22     ;PUSH Bytes
IP              22         ;Interpolate Point
IP              15         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'at': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   2 1 0     ;PUSH Bytes
CALL            0 1 2      ;CALL function
                           #--- PUSHB_1   49        ;PUSH Bytes
SHP[rp1]        49         ;SHift Point using reference point
                           #--- PUSHB_2   51 6      ;PUSH Bytes
MIRP[min,black] estemtc 51 ;Move Indirect Relative Point
                           #--- PUSHB_1   18        ;PUSH Bytes
SHP[rp2]        18         ;SHift Point using reference point
                           #--- PUSHB_3   43 5 0    ;PUSH Bytes
CALL            0 5 43     ;CALL function
                           #--- PUSHB_2   24 6      ;PUSH Bytes
MIRP[min,black] estemtc 24 ;Move Indirect Relative Point
                           #--- PUSHB_3   8 3 0     ;PUSH Bytes
CALL            0 3 8      ;CALL function
                           #--- PUSHB_1   12        ;PUSH Bytes
SHP[rp1]        12         ;SHift Point using reference point
                           #--- PUSHB_2   57 6      ;PUSH Bytes
MIRP[min,black] estemtc 57 ;Move Indirect Relative Point
                           #--- PUSHB_1   37        ;PUSH Bytes
MDAP[rnd]       37         ;Move Direct Absolute Point
                           #--- PUSHB_2   30 6      ;PUSH Bytes
MIRP[min,black] estemtc 30 ;Move Indirect Relative Point
                           #--- PUSHB_3   30 37 10  ;PUSH Bytes
CALL            10 37 30   ;CALL function
                           #--- PUSHB_4   64 30 34 9 ;PUSH Bytes
CALL            9 34 30 64 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   63        ;PUSH Bytes
MDAP[rnd]       63         ;Move Direct Absolute Point
                           #--- PUSHB_1   40        ;PUSH Bytes
MDRP[rp0,rnd,white] 40         ;Move Direct Relative Point
                           #--- PUSHB_2   27 10     ;PUSH Bytes
MIRP[min,black] estemw 27  ;Move Indirect Relative Point
                           #--- PUSHB_1   27        ;PUSH Bytes
SRP0            27         ;Set Reference Point 0
                           #--- PUSHB_2   5 1       ;PUSH Bytes
CALL            1 5        ;CALL function
                           #--- PUSHB_2   60 10     ;PUSH Bytes
MIRP[min,black] estemw 60  ;Move Indirect Relative Point
                           #--- PUSHB_1   60        ;PUSH Bytes
SRP0            60         ;Set Reference Point 0
                           #--- PUSHB_2   54 1      ;PUSH Bytes
CALL            1 54       ;CALL function
                           #--- PUSHB_5   16 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 16 ;CALL function
                           #--- PUSHB_1   16        ;PUSH Bytes
SRP0            16         ;Set Reference Point 0
                           #--- PUSHB_2   21 1      ;PUSH Bytes
CALL            1 21       ;CALL function
                           #--- PUSHB_2   46 10     ;PUSH Bytes
MIRP[min,black] estemw 46  ;Move Indirect Relative Point
                           #--- PUSHB_2   64 1      ;PUSH Bytes
CALL            1 64       ;CALL function
                           #--- PUSHB_2   54 60     ;PUSH Bytes
SRP1            60         ;Set Reference Point 1
SRP2            54         ;Set Reference Point 2
                           #--- PUSHB_7   0 2 24 30 37 43 8 ;PUSH Bytes
                           #--- DEPTH     #7        ;DEPTH of the stack
SLOOP           7          ;Set LOOP variable
IP              8 43 37 30 24 2 0 ;Interpolate Point
                           #--- PUSHB_1   16        ;PUSH Bytes
SRP1            16         ;Set Reference Point 1
                           #--- PUSHB_3   12 11 49  ;PUSH Bytes
IP              49         ;Interpolate Point
IP              11         ;Interpolate Point
IP              12         ;Interpolate Point
                           #--- PUSHB_1   21        ;PUSH Bytes
SRP2            21         ;Set Reference Point 2
                           #--- PUSHB_1   13        ;PUSH Bytes
IP              13         ;Interpolate Point
                           #--- PUSHB_1   46        ;PUSH Bytes
SRP1            46         ;Set Reference Point 1
                           #--- PUSHB_1   33        ;PUSH Bytes
IP              33         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   51 2      ;PUSH Bytes
SRP1            2          ;Set Reference Point 1
SRP2            51         ;Set Reference Point 2
                           #--- PUSHB_1   0         ;PUSH Bytes
IP              0          ;Interpolate Point
                           #--- PUSHB_1   57        ;PUSH Bytes
SRP1            57         ;Set Reference Point 1
                           #--- PUSHB_6   16 5 21 27 40 46 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              46 40 27 21 5 16 ;Interpolate Point
                           #--- PUSHB_1   8         ;PUSH Bytes
SRP2            8          ;Set Reference Point 2
                           #--- PUSHB_1   11        ;PUSH Bytes
IP              11         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'b': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_3   13 1 0    ;PUSH Bytes
CALL            0 1 13     ;CALL function
                           #--- PUSHB_2   20 6      ;PUSH Bytes
MIRP[min,black] estemtc 20 ;Move Indirect Relative Point
                           #--- PUSHB_3   2 5 0     ;PUSH Bytes
CALL            0 5 2      ;CALL function
                           #--- PUSHB_3   7 3 0     ;PUSH Bytes
CALL            0 3 7      ;CALL function
                           #--- PUSHB_2   26 6      ;PUSH Bytes
MIRP[min,black] estemtc 26 ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   29        ;PUSH Bytes
#MDAP[rnd]       29         ;Move Direct Absolute Point
#                           #--- PUSHB_1   1         ;PUSH Bytes
#MDRP[rp0,rnd,white] 1          ;Move Direct Relative Point
#                           #--- PUSHB_2   0 10      ;PUSH Bytes
#MIRP[min,black] estemw 0   ;Move Indirect Relative Point
#                           #--- PUSHB_2   3 17      ;PUSH Bytes
#SHP[rp2]        17         ;SHift Point using reference point
#SHP[rp2]        3          ;SHift Point using reference point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#SRP0            0          ;Set Reference Point 0
#                           #--- PUSHB_2   23 1      ;PUSH Bytes
#CALL            1 23       ;CALL function
#                           #--- PUSHB_2   10 12     ;PUSH Bytes
#MIRP[min,black] ecstemw 10 ;Move Indirect Relative Point
#                           #--- PUSHB_2   30 1      ;PUSH Bytes
#CALL            1 30       ;CALL function
#                           #--- PUSHB_2   23 0      ;PUSH Bytes
#SRP1            0          ;Set Reference Point 1
#SRP2            23         ;Set Reference Point 2
#                           #--- PUSHB_2   7 13      ;PUSH Bytes
#IP              13         ;Interpolate Point
#IP              7          ;Interpolate Point
u_x2(29,1,'estemw',(4,17,16), 23,'estemwc',10,30)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   20 1      ;PUSH Bytes
SRP1            1          ;Set Reference Point 1
SRP2            20         ;Set Reference Point 2
                           #--- PUSHB_1   16        ;PUSH Bytes
IP              16         ;Interpolate Point
                           #--- PUSHB_1   26        ;PUSH Bytes
SRP1            26         ;Set Reference Point 1
                           #--- PUSHB_2   10 17     ;PUSH Bytes
IP              17         ;Interpolate Point
IP              10         ;Interpolate Point
                           #--- PUSHB_1   7         ;PUSH Bytes
SRP2            7          ;Set Reference Point 2
                           #--- PUSHB_1   4         ;PUSH Bytes
IP              4          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'backslash': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_1   3         ;PUSH Bytes
SHP[rp1]        3          ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   4         ;PUSH Bytes
MDAP[rnd]       4          ;Move Direct Absolute Point
                           #--- PUSHB_1   1         ;PUSH Bytes
MDRP[rp0,rnd,white] 1          ;Move Direct Relative Point
                           #--- PUSHB_5   3 12 0 7 4 ;PUSH Bytes
CALL            4 7 0 12 3 ;CALL function
                           #--- PUSHB_2   5 1       ;PUSH Bytes
CALL            1 5        ;CALL function
                           #--- PUSHB_1   54        ;PUSH Bytes
SMD             54         ;Set Minimum Distance
                           #--- PUSHB_2   2 3       ;PUSH Bytes
SDPVTL[orthog]  3 2        ;Set Dual Projection Vector To Line
                           #--- PUSHB_1   3         ;PUSH Bytes
SRP0            3          ;Set Reference Point 0
                           #--- PUSHB_1   2         ;PUSH Bytes
MDRP[grey]      2          ;Move Direct Relative Point
                           #--- PUSHB_2   0 15      ;PUSH Bytes
MIRP[rp0,min,black] cvt_15 0   ;Move Indirect Relative Point
SFVTCA[y-axis]             ;Set Freedom Vector To Coordinate Axis
                           #--- PUSHB_1   1         ;PUSH Bytes
MDRP[grey]      1          ;Move Direct Relative Point
SPVTCA[y-axis]             ;Set Projection Vector To Coordinate Axis
                           #--- PUSHB_2   1 2       ;PUSH Bytes
MDAP[no-rnd]    2          ;Move Direct Absolute Point
MDAP[no-rnd]    1          ;Move Direct Absolute Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   0 2       ;PUSH Bytes
MDAP[no-rnd]    2          ;Move Direct Absolute Point
MDAP[no-rnd]    0          ;Move Direct Absolute Point
                           #--- PUSHB_1   64        ;PUSH Bytes
SMD             64         ;Set Minimum Distance
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'bar': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 0 0     ;PUSH Bytes
CALL            0 0 0      ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   4         ;PUSH Bytes
MDAP[rnd]       4          ;Move Direct Absolute Point
                           #--- PUSHB_1   0         ;PUSH Bytes
MDRP[rp0,rnd,white] 0          ;Move Direct Relative Point
                           #--- PUSHB_2   3 10      ;PUSH Bytes
MIRP[min,black] estemw 3   ;Move Indirect Relative Point
                           #--- PUSHB_2   3 10      ;PUSH Bytes
MIRP[min,black] estemw 3   ;Move Indirect Relative Point
                           #--- PUSHB_2   5 1       ;PUSH Bytes
CALL            1 5        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'braceleft': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 0 0     ;PUSH Bytes
CALL            0 0 1      ;CALL function
                           #--- PUSHB_2   33 9      ;PUSH Bytes
MIRP[min,black] estemt 33  ;Move Indirect Relative Point
                           #--- PUSHB_1   8         ;PUSH Bytes
MDAP[rnd]       8          ;Move Direct Absolute Point
                           #--- PUSHB_5   9 8 0 50 4 ;PUSH Bytes
CALL            4 50 0 8 9 ;CALL function
                           #--- PUSHB_1   19        ;PUSH Bytes
MDAP[rnd]       19         ;Move Direct Absolute Point
                           #--- PUSHB_2   16 9      ;PUSH Bytes
MIRP[min,black] estemt 16  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   35        ;PUSH Bytes
MDAP[rnd]       35         ;Move Direct Absolute Point
                           #--- PUSHB_1   4         ;PUSH Bytes
MDRP[rp0,rnd,white] 4          ;Move Direct Relative Point
                           #--- PUSHB_1   12        ;PUSH Bytes
SHP[rp2]        12         ;SHift Point using reference point
                           #--- PUSHB_2   30 10     ;PUSH Bytes
MIRP[min,black] estemw 30  ;Move Indirect Relative Point
                           #--- PUSHB_1   22        ;PUSH Bytes
SHP[rp2]        22         ;SHift Point using reference point
                           #--- PUSHB_3   30 4 10   ;PUSH Bytes
CALL            10 4 30    ;CALL function
                           #--- PUSHB_4   64 30 0 9 ;PUSH Bytes
CALL            9 0 30 64  ;CALL function
                           #--- PUSHB_1   17        ;PUSH Bytes
SHP[rp2]        17         ;SHift Point using reference point
                           #--- PUSHB_2   36 1      ;PUSH Bytes
CALL            1 36       ;CALL function
                           #--- PUSHB_2   30 4      ;PUSH Bytes
SRP1            4          ;Set Reference Point 1
SRP2            30         ;Set Reference Point 2
                           #--- PUSHB_1   26        ;PUSH Bytes
IP              26         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   8 33      ;PUSH Bytes
SRP1            33         ;Set Reference Point 1
SRP2            8          ;Set Reference Point 2
                           #--- PUSHB_2   4 29      ;PUSH Bytes
IP              29         ;Interpolate Point
IP              4          ;Interpolate Point
                           #--- PUSHB_1   9         ;PUSH Bytes
SRP1            9          ;Set Reference Point 1
                           #--- PUSHB_1   26        ;PUSH Bytes
IP              26         ;Interpolate Point
                           #--- PUSHB_1   19        ;PUSH Bytes
SRP2            19         ;Set Reference Point 2
                           #--- PUSHB_2   13 24     ;PUSH Bytes
IP              24         ;Interpolate Point
IP              13         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'braceright': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 0 0     ;PUSH Bytes
CALL            0 0 0      ;CALL function
                           #--- PUSHB_2   1 9       ;PUSH Bytes
MIRP[min,black] estemt 1   ;Move Indirect Relative Point
                           #--- PUSHB_1   27        ;PUSH Bytes
MDAP[rnd]       27         ;Move Direct Absolute Point
                           #--- PUSHB_5   26 8 0 50 4 ;PUSH Bytes
CALL            4 50 0 8 26 ;CALL function
                           #--- PUSHB_1   17        ;PUSH Bytes
MDAP[rnd]       17         ;Move Direct Absolute Point
                           #--- PUSHB_2   18 9      ;PUSH Bytes
MIRP[min,black] estemt 18  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   35        ;PUSH Bytes
MDAP[rnd]       35         ;Move Direct Absolute Point
                           #--- PUSHB_1   5         ;PUSH Bytes
MDRP[rp0,rnd,white] 5          ;Move Direct Relative Point
                           #--- PUSHB_1   12        ;PUSH Bytes
SHP[rp2]        12         ;SHift Point using reference point
                           #--- PUSHB_2   31 10     ;PUSH Bytes
MIRP[min,black] estemw 31  ;Move Indirect Relative Point
                           #--- PUSHB_1   22        ;PUSH Bytes
SHP[rp2]        22         ;SHift Point using reference point
                           #--- PUSHB_3   5 31 10   ;PUSH Bytes
CALL            10 31 5    ;CALL function
                           #--- PUSHB_4   64 5 0 9  ;PUSH Bytes
CALL            9 0 5 64   ;CALL function
                           #--- PUSHB_1   17        ;PUSH Bytes
SHP[rp2]        17         ;SHift Point using reference point
                           #--- PUSHB_2   36 1      ;PUSH Bytes
CALL            1 36       ;CALL function
                           #--- PUSHB_2   31 5      ;PUSH Bytes
SRP1            5          ;Set Reference Point 1
SRP2            31         ;Set Reference Point 2
                           #--- PUSHB_1   9         ;PUSH Bytes
IP              9          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   27 1      ;PUSH Bytes
SRP1            1          ;Set Reference Point 1
SRP2            27         ;Set Reference Point 2
                           #--- PUSHB_2   7 31      ;PUSH Bytes
IP              31         ;Interpolate Point
IP              7          ;Interpolate Point
                           #--- PUSHB_1   26        ;PUSH Bytes
SRP1            26         ;Set Reference Point 1
                           #--- PUSHB_1   9         ;PUSH Bytes
IP              9          ;Interpolate Point
                           #--- PUSHB_1   17        ;PUSH Bytes
SRP2            17         ;Set Reference Point 2
                           #--- PUSHB_2   12 22     ;PUSH Bytes
IP              22         ;Interpolate Point
IP              12         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'bracketleft': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   2 5 0     ;PUSH Bytes
CALL            0 5 2      ;CALL function
                           #--- PUSHB_2   4 9       ;PUSH Bytes
MIRP[min,black] estemt 4   ;Move Indirect Relative Point
                           #--- PUSHB_1   7         ;PUSH Bytes
MDAP[rnd]       7          ;Move Direct Absolute Point
                           #--- PUSHB_2   5 9       ;PUSH Bytes
MIRP[min,black] estemt 5   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   8         ;PUSH Bytes
MDAP[rnd]       8          ;Move Direct Absolute Point
                           #--- PUSHB_1   0         ;PUSH Bytes
MDRP[rp0,rnd,white] 0          ;Move Direct Relative Point
                           #--- PUSHB_5   7 12 0 11 4 ;PUSH Bytes
CALL            4 11 0 12 7 ;CALL function
                           #--- PUSHB_1   2         ;PUSH Bytes
SHP[rp2]        2          ;SHift Point using reference point
                           #--- PUSHB_2   5 10      ;PUSH Bytes
MIRP[min,black] estemw 5   ;Move Indirect Relative Point
                           #--- PUSHB_5   7 12 0 11 4 ;PUSH Bytes
CALL            4 11 0 12 7 ;CALL function
                           #--- PUSHB_1   3         ;PUSH Bytes
SHP[rp2]        3          ;SHift Point using reference point
                           #--- PUSHB_2   9 1       ;PUSH Bytes
CALL            1 9        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'bracketright': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   6 5 0     ;PUSH Bytes
CALL            0 5 6      ;CALL function
                           #--- PUSHB_2   5 9       ;PUSH Bytes
MIRP[min,black] estemt 5   ;Move Indirect Relative Point
                           #--- PUSHB_1   1         ;PUSH Bytes
MDAP[rnd]       1          ;Move Direct Absolute Point
                           #--- PUSHB_2   2 9       ;PUSH Bytes
MIRP[min,black] estemt 2   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   8         ;PUSH Bytes
MDAP[rnd]       8          ;Move Direct Absolute Point
                           #--- PUSHB_1   1         ;PUSH Bytes
MDRP[rp0,rnd,white] 1          ;Move Direct Relative Point
                           #--- PUSHB_1   5         ;PUSH Bytes
SHP[rp2]        5          ;SHift Point using reference point
                           #--- PUSHB_5   0 12 0 11 4 ;PUSH Bytes
CALL            4 11 0 12 0 ;CALL function
                           #--- PUSHB_1   0         ;PUSH Bytes
SRP0            0          ;Set Reference Point 0
                           #--- PUSHB_2   3 10      ;PUSH Bytes
MIRP[min,black] estemw 3   ;Move Indirect Relative Point
                           #--- PUSHB_1   3         ;PUSH Bytes
MDAP[rnd]       3          ;Move Direct Absolute Point
                           #--- PUSHB_1   0         ;PUSH Bytes
SRP0            0          ;Set Reference Point 0
                           #--- PUSHB_5   5 12 0 11 4 ;PUSH Bytes
CALL            4 11 0 12 5 ;CALL function
                           #--- PUSHB_1   5         ;PUSH Bytes
MDAP[rnd]       5          ;Move Direct Absolute Point
                           #--- PUSHB_2   9 1       ;PUSH Bytes
CALL            1 9        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'brokenbar': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   8         ;PUSH Bytes
MDAP[rnd]       8          ;Move Direct Absolute Point
                           #--- PUSHB_1   5         ;PUSH Bytes
MDRP[rp0,rnd,white] 5          ;Move Direct Relative Point
                           #--- PUSHB_1   1         ;PUSH Bytes
SHP[rp2]        1          ;SHift Point using reference point
                           #--- PUSHB_5   4 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 4 ;CALL function
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp2]        0          ;SHift Point using reference point
                           #--- PUSHB_5   4 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 4 ;CALL function
                           #--- PUSHB_2   9 1       ;PUSH Bytes
CALL            1 9        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'bullet': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   4         ;PUSH Bytes
MDAP[rnd]       4          ;Move Direct Absolute Point
                           #--- PUSHB_5   8 6 0 7 4 ;PUSH Bytes
CALL            4 7 0 6 8  ;CALL function
                           #--- PUSHB_5   8 6 0 7 4 ;PUSH Bytes
CALL            4 7 0 6 8  ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   11        ;PUSH Bytes
MDAP[rnd]       11         ;Move Direct Absolute Point
                           #--- PUSHB_1   6         ;PUSH Bytes
MDRP[rp0,rnd,white] 6          ;Move Direct Relative Point
                           #--- PUSHB_5   0 12 0 7 4 ;PUSH Bytes
CALL            4 7 0 12 0 ;CALL function
                           #--- PUSHB_5   0 12 0 7 4 ;PUSH Bytes
CALL            4 7 0 12 0 ;CALL function
                           #--- PUSHB_2   12 1      ;PUSH Bytes
CALL            1 12       ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'c': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   4 1 0     ;PUSH Bytes
CALL            0 1 4      ;CALL function
                           #--- PUSHB_2   23 6      ;PUSH Bytes
MIRP[min,black] estemtc 23 ;Move Indirect Relative Point
                           #--- PUSHB_3   23 4 10   ;PUSH Bytes
CALL            10 4 23    ;CALL function
                           #--- PUSHB_4   64 23 1 9 ;PUSH Bytes
CALL            9 1 23 64  ;CALL function
                           #--- PUSHB_3   10 3 0    ;PUSH Bytes
CALL            0 3 10     ;CALL function
                           #--- PUSHB_2   17 6      ;PUSH Bytes
MIRP[min,black] estemtc 17 ;Move Indirect Relative Point
                           #--- PUSHB_3   17 10 10  ;PUSH Bytes
CALL            10 10 17   ;CALL function
                           #--- PUSHB_4   64 17 13 9 ;PUSH Bytes
CALL            9 13 17 64 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   26        ;PUSH Bytes
#MDAP[rnd]       26         ;Move Direct Absolute Point
#                           #--- PUSHB_1   7         ;PUSH Bytes
#MDRP[rp0,rnd,white] 7          ;Move Direct Relative Point
#                           #--- PUSHB_2   20 12     ;PUSH Bytes
#MIRP[min,black] ecstemw 20 ;Move Indirect Relative Point
#                           #--- PUSHB_1   20        ;PUSH Bytes
#SRP0            20         ;Set Reference Point 0
#                           #--- PUSHB_2   0 1       ;PUSH Bytes
#CALL            1 0        ;CALL function
#                           #--- PUSHB_1   14        ;PUSH Bytes
#SHP[rp2]        14         ;SHift Point using reference point
#                           #--- PUSHB_2   1 10      ;PUSH Bytes
#MIRP[min,black] estemw 1   ;Move Indirect Relative Point
#                           #--- PUSHB_1   13        ;PUSH Bytes
#SHP[rp2]        13         ;SHift Point using reference point
#                           #--- PUSHB_2   27 1      ;PUSH Bytes
#CALL            1 27       ;CALL function
#                           #--- PUSHB_2   0 20      ;PUSH Bytes
#SRP1            20         ;Set Reference Point 1
#SRP2            0          ;Set Reference Point 2
#                           #--- PUSHB_2   4 10      ;PUSH Bytes
#IP              10         ;Interpolate Point
#IP              4          ;Interpolate Point
u_x2(26,7,'estemwc',20, (0,14),'estemtc',(1,13),27)
#
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   17 23     ;PUSH Bytes
SRP1            23         ;Set Reference Point 1
SRP2            17         ;Set Reference Point 2
                           #--- PUSHB_1   7         ;PUSH Bytes
IP              7          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'cedilla': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   6 0 0     ;PUSH Bytes
CALL            0 0 6      ;CALL function
                           #--- PUSHB_2   14 8      ;PUSH Bytes
MIRP[min,black] cvt_8 14   ;Move Indirect Relative Point
                           #--- PUSHB_1   9         ;PUSH Bytes
DUP             9          ;DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
SRP1            &_DUP_2    ;Set Reference Point 1
                           #--- PUSHB_5   10 8 0 64 4 ;PUSH Bytes
CALL            4 64 0 8 10 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   21        ;PUSH Bytes
MDAP[rnd]       21         ;Move Direct Absolute Point
                           #--- PUSHB_1   17        ;PUSH Bytes
MDRP[rp0,rnd,white] 17         ;Move Direct Relative Point
                           #--- PUSHB_5   3 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 3 ;CALL function
                           #--- PUSHB_2   22 1      ;PUSH Bytes
CALL            1 22       ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'cent': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   28 1 0    ;PUSH Bytes
CALL            0 1 28     ;CALL function
                           #--- PUSHB_1   2         ;PUSH Bytes
SHP[rp1]        2          ;SHift Point using reference point
                           #--- PUSHB_2   20 8      ;PUSH Bytes
MIRP[min,black] cvt_8 20   ;Move Indirect Relative Point
                           #--- PUSHB_1   29        ;PUSH Bytes
SHP[rp2]        29         ;SHift Point using reference point
                           #--- PUSHB_3   28 20 10  ;PUSH Bytes
CALL            10 20 28   ;CALL function
                           #--- PUSHB_4   64 28 1 9 ;PUSH Bytes
CALL            9 1 28 64  ;CALL function
                           #--- PUSHB_3   9 5 0     ;PUSH Bytes
CALL            0 5 9      ;CALL function
                           #--- PUSHB_5   8 30 1 9 13 ;PUSH Bytes
CALL            13 9 1 30 8 ;CALL function
                           #--- PUSHB_1   19        ;PUSH Bytes
SHP[rp1]        19         ;SHift Point using reference point
                           #--- PUSHB_2   8 8       ;PUSH Bytes
MIRP[min,black] cvt_8 8    ;Move Indirect Relative Point
                           #--- PUSHB_1   11        ;PUSH Bytes
SHP[rp2]        11         ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   36        ;PUSH Bytes
MDAP[rnd]       36         ;Move Direct Absolute Point
                           #--- PUSHB_1   5         ;PUSH Bytes
MDRP[rp0,rnd,white] 5          ;Move Direct Relative Point
                           #--- PUSHB_5   33 10 0 30 4 ;PUSH Bytes
CALL            4 30 0 10 33 ;CALL function
                           #--- PUSHB_1   33        ;PUSH Bytes
SRP0            33         ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_2   8 29      ;PUSH Bytes
SHP[rp2]        29         ;SHift Point using reference point
SHP[rp2]        8          ;SHift Point using reference point
                           #--- PUSHB_5   0 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 0 ;CALL function
                           #--- PUSHB_2   10 19     ;PUSH Bytes
SHP[rp2]        19         ;SHift Point using reference point
SHP[rp2]        10         ;SHift Point using reference point
                           #--- PUSHB_3   0 1 10    ;PUSH Bytes
CALL            10 1 0     ;CALL function
                           #--- PUSHB_4   64 0 25 9 ;PUSH Bytes
CALL            9 25 0 64  ;CALL function
                           #--- PUSHB_1   14        ;PUSH Bytes
SHP[rp2]        14         ;SHift Point using reference point
                           #--- PUSHB_2   37 1      ;PUSH Bytes
CALL            1 37       ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   20 28     ;PUSH Bytes
SRP1            28         ;Set Reference Point 1
SRP2            20         ;Set Reference Point 2
                           #--- PUSHB_1   25        ;PUSH Bytes
IP              25         ;Interpolate Point
                           #--- PUSHB_1   30        ;PUSH Bytes
SRP1            30         ;Set Reference Point 1
                           #--- PUSHB_5   5 16 15 23 24 ;PUSH Bytes
                           #--- DEPTH     #5        ;DEPTH of the stack
SLOOP           5          ;Set LOOP variable
IP              24 23 15 16 5 ;Interpolate Point
                           #--- PUSHB_1   8         ;PUSH Bytes
SRP2            8          ;Set Reference Point 2
                           #--- PUSHB_1   14        ;PUSH Bytes
IP              14         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'colon': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   4 1 0     ;PUSH Bytes
CALL            0 1 4      ;CALL function
                           #--- PUSHB_2   5 6       ;PUSH Bytes
MIRP[min,black] estemtc 5  ;Move Indirect Relative Point
                           #--- PUSHB_3   1 3 0     ;PUSH Bytes
CALL            0 3 1      ;CALL function
                           #--- PUSHB_2   0 6       ;PUSH Bytes
MIRP[min,black] estemtc 0  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   8         ;PUSH Bytes
MDAP[rnd]       8          ;Move Direct Absolute Point
                           #--- PUSHB_1   4         ;PUSH Bytes
MDRP[rp0,rnd,white] 4          ;Move Direct Relative Point
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp2]        0          ;SHift Point using reference point
                           #--- PUSHB_2   7 12      ;PUSH Bytes
MIRP[min,black] ecstemw 7  ;Move Indirect Relative Point
                           #--- PUSHB_1   2         ;PUSH Bytes
SHP[rp2]        2          ;SHift Point using reference point
                           #--- PUSHB_2   7 12      ;PUSH Bytes
MIRP[min,black] ecstemw 7  ;Move Indirect Relative Point
                           #--- PUSHB_2   9 1       ;PUSH Bytes
CALL            1 9        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'comma': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_5   1 6 0 41 4 ;PUSH Bytes
CALL            4 41 0 6 1 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   11        ;PUSH Bytes
MDAP[rnd]       11         ;Move Direct Absolute Point
                           #--- PUSHB_1   0         ;PUSH Bytes
MDRP[rp0,rnd,white] 0          ;Move Direct Relative Point
                           #--- PUSHB_5   3 12 0 21 4 ;PUSH Bytes
CALL            4 21 0 12 3 ;CALL function
                           #--- PUSHB_1   3         ;PUSH Bytes
SRP0            3          ;Set Reference Point 0
                           #--- PUSHB_5   10 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 10 ;CALL function
                           #--- PUSHB_1   10        ;PUSH Bytes
MDAP[rnd]       10         ;Move Direct Absolute Point
                           #--- PUSHB_2   12 1      ;PUSH Bytes
CALL            1 12       ;CALL function
                           #--- PUSHB_2   3 10      ;PUSH Bytes
SRP1            10         ;Set Reference Point 1
SRP2            3          ;Set Reference Point 2
                           #--- PUSHB_1   6         ;PUSH Bytes
IP              6          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'copyright': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   33 4 0    ;PUSH Bytes
CALL            0 4 33     ;CALL function
                           #--- PUSHB_2   41 8      ;PUSH Bytes
MIRP[min,black] cvt_8 41   ;Move Indirect Relative Point
                           #--- PUSHB_3   36 3 0    ;PUSH Bytes
CALL            0 3 36     ;CALL function
                           #--- PUSHB_5   37 9 0 33 4 ;PUSH Bytes
CALL            4 33 0 9 37 ;CALL function
                           #--- PUSHB_1   3         ;PUSH Bytes
MDAP[rnd]       3          ;Move Direct Absolute Point
                           #--- PUSHB_5   21 7 0 56 4 ;PUSH Bytes
CALL            4 56 0 7 21 ;CALL function
                           #--- PUSHB_1   27        ;PUSH Bytes
MDAP[rnd]       27         ;Move Direct Absolute Point
                           #--- PUSHB_2   47 8      ;PUSH Bytes
MIRP[min,black] cvt_8 47   ;Move Indirect Relative Point
                           #--- PUSHB_4   24 47 27 8 ;PUSH Bytes
CALL            8 27 47 24 ;CALL function
                           #--- PUSHB_5   51 9 0 33 4 ;PUSH Bytes
CALL            4 33 0 9 51 ;CALL function
                           #--- PUSHB_1   15        ;PUSH Bytes
MDAP[rnd]       15         ;Move Direct Absolute Point
                           #--- PUSHB_5   9 7 0 56 4 ;PUSH Bytes
CALL            4 56 0 7 9 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   52        ;PUSH Bytes
MDAP[rnd]       52         ;Move Direct Absolute Point
                           #--- PUSHB_1   6         ;PUSH Bytes
MDRP[rp0,rnd,white] 6          ;Move Direct Relative Point
                           #--- PUSHB_5   18 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 18 ;CALL function
                           #--- PUSHB_1   18        ;PUSH Bytes
SRP0            18         ;Set Reference Point 0
                           #--- PUSHB_2   30 1      ;PUSH Bytes
CALL            1 30       ;CALL function
                           #--- PUSHB_5   44 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 44 ;CALL function
                           #--- PUSHB_1   44        ;PUSH Bytes
SRP0            44         ;Set Reference Point 0
                           #--- PUSHB_2   12 1      ;PUSH Bytes
CALL            1 12       ;CALL function
                           #--- PUSHB_5   0 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 0 ;CALL function
                           #--- PUSHB_2   53 1      ;PUSH Bytes
CALL            1 53       ;CALL function
                           #--- PUSHB_2   12 44     ;PUSH Bytes
SRP1            44         ;Set Reference Point 1
SRP2            12         ;Set Reference Point 2
                           #--- PUSHB_8   9 3 15 21 24 27 33 36 ;PUSH Bytes
                           #--- DEPTH     #8        ;DEPTH of the stack
SLOOP           8          ;Set LOOP variable
IP              36 33 27 24 21 15 3 9 ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   37 51     ;PUSH Bytes
SRP1            51         ;Set Reference Point 1
SRP2            37         ;Set Reference Point 2
                           #--- PUSHB_6   6 12 18 0 30 44 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              44 30 0 18 12 6 ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'currency': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   14 4 0    ;PUSH Bytes
CALL            0 4 14     ;CALL function
                           #--- PUSHB_1   22        ;PUSH Bytes
SHP[rp1]        22         ;SHift Point using reference point
                           #--- PUSHB_1   0         ;PUSH Bytes
MDAP[rnd]       0          ;Move Direct Absolute Point
                           #--- PUSHB_2   36 8      ;PUSH Bytes
MIRP[min,black] cvt_8 36   ;Move Indirect Relative Point
                           #--- PUSHB_1   42        ;PUSH Bytes
MDAP[rnd]       42         ;Move Direct Absolute Point
                           #--- PUSHB_2   18 8      ;PUSH Bytes
MIRP[min,black] cvt_8 18   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   48        ;PUSH Bytes
MDAP[rnd]       48         ;Move Direct Absolute Point
                           #--- PUSHB_1   9         ;PUSH Bytes
MDRP[rp0,rnd,white] 9          ;Move Direct Relative Point
                           #--- PUSHB_5   45 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 45 ;CALL function
                           #--- PUSHB_1   45        ;PUSH Bytes
SRP0            45         ;Set Reference Point 0
                           #--- PUSHB_2   39 1      ;PUSH Bytes
CALL            1 39       ;CALL function
                           #--- PUSHB_5   27 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 27 ;CALL function
                           #--- PUSHB_2   49 1      ;PUSH Bytes
CALL            1 49       ;CALL function
                           #--- PUSHB_2   45 9      ;PUSH Bytes
SRP1            9          ;Set Reference Point 1
SRP2            45         ;Set Reference Point 2
                           #--- PUSHB_2   6 12      ;PUSH Bytes
IP              12         ;Interpolate Point
IP              6          ;Interpolate Point
                           #--- PUSHB_1   39        ;PUSH Bytes
SRP1            39         ;Set Reference Point 1
                           #--- PUSHB_4   3 15 21 33 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              33 21 15 3 ;Interpolate Point
                           #--- PUSHB_1   27        ;PUSH Bytes
SRP2            27         ;Set Reference Point 2
                           #--- PUSHB_2   24 30     ;PUSH Bytes
IP              30         ;Interpolate Point
IP              24         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   36 0      ;PUSH Bytes
SRP1            0          ;Set Reference Point 1
SRP2            36         ;Set Reference Point 2
                           #--- PUSHB_2   3 33      ;PUSH Bytes
IP              33         ;Interpolate Point
IP              3          ;Interpolate Point
                           #--- PUSHB_1   42        ;PUSH Bytes
SRP1            42         ;Set Reference Point 1
                           #--- PUSHB_4   6 12 24 30 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              30 24 12 6 ;Interpolate Point
                           #--- PUSHB_1   18        ;PUSH Bytes
SRP2            18         ;Set Reference Point 2
                           #--- PUSHB_2   15 21     ;PUSH Bytes
IP              21         ;Interpolate Point
IP              15         ;Interpolate Point
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP1            14         ;Set Reference Point 1
                           #--- PUSHB_2   13 23     ;PUSH Bytes
IP              23         ;Interpolate Point
IP              13         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'd': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_3   4 1 0     ;PUSH Bytes
CALL            0 1 4      ;CALL function
                           #--- PUSHB_2   26 6      ;PUSH Bytes
MIRP[min,black] estemtc 26 ;Move Indirect Relative Point
                           #--- PUSHB_3   14 5 0    ;PUSH Bytes
CALL            0 5 14     ;CALL function
                           #--- PUSHB_3   10 3 0    ;PUSH Bytes
CALL            0 3 10     ;CALL function
                           #--- PUSHB_2   20 6      ;PUSH Bytes
MIRP[min,black] estemtc 20 ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   29        ;PUSH Bytes
#MDAP[rnd]       29         ;Move Direct Absolute Point
#                           #--- PUSHB_1   7         ;PUSH Bytes
#MDRP[rp0,rnd,white] 7          ;Move Direct Relative Point
#                           #--- PUSHB_2   23 12     ;PUSH Bytes
#MIRP[min,black] ecstemw 23 ;Move Indirect Relative Point
#                           #--- PUSHB_1   23        ;PUSH Bytes
#SRP0            23         ;Set Reference Point 0
#                           #--- PUSHB_2   0 1       ;PUSH Bytes
#CALL            1 0        ;CALL function
#                           #--- PUSHB_2   13 17     ;PUSH Bytes
#SHP[rp2]        17         ;SHift Point using reference point
#SHP[rp2]        13         ;SHift Point using reference point
#                           #--- PUSHB_2   16 10     ;PUSH Bytes
#MIRP[min,black] estemw 16  ;Move Indirect Relative Point
#                           #--- PUSHB_2   30 1      ;PUSH Bytes
#CALL            1 30       ;CALL function
#                           #--- PUSHB_2   0 23      ;PUSH Bytes
#SRP1            23         ;Set Reference Point 1
#SRP2            0          ;Set Reference Point 2
#                           #--- PUSHB_2   4 10      ;PUSH Bytes
#IP              10         ;Interpolate Point
#IP              4          ;Interpolate Point
u_x2(29,7,'estemwc',23, (13,17,1),'estemw',16,30)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   26 0      ;PUSH Bytes
SRP1            0          ;Set Reference Point 1
SRP2            26         ;Set Reference Point 2
                           #--- PUSHB_1   1         ;PUSH Bytes
IP              1          ;Interpolate Point
                           #--- PUSHB_1   20        ;PUSH Bytes
SRP1            20         ;Set Reference Point 1
                           #--- PUSHB_2   7 17      ;PUSH Bytes
IP              17         ;Interpolate Point
IP              7          ;Interpolate Point
                           #--- PUSHB_1   10        ;PUSH Bytes
SRP2            10         ;Set Reference Point 2
                           #--- PUSHB_1   13        ;PUSH Bytes
IP              13         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'dagger': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   6 4 0     ;PUSH Bytes
CALL            0 4 6      ;CALL function
                           #--- PUSHB_1   10        ;PUSH Bytes
SHP[rp1]        10         ;SHift Point using reference point
                           #--- PUSHB_2   5 7       ;PUSH Bytes
MIRP[min,black] cvt_7 5    ;Move Indirect Relative Point
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp2]        0          ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   12        ;PUSH Bytes
MDAP[rnd]       12         ;Move Direct Absolute Point
                           #--- PUSHB_1   3         ;PUSH Bytes
MDRP[rp0,rnd,white] 3          ;Move Direct Relative Point
                           #--- PUSHB_1   7         ;PUSH Bytes
SHP[rp2]        7          ;SHift Point using reference point
                           #--- PUSHB_5   2 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 2 ;CALL function
                           #--- PUSHB_1   9         ;PUSH Bytes
SHP[rp2]        9          ;SHift Point using reference point
                           #--- PUSHB_2   13 1      ;PUSH Bytes
CALL            1 13       ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'daggerdbl': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   5         ;PUSH Bytes
MDAP[rnd]       5          ;Move Direct Absolute Point
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_2   6 7       ;PUSH Bytes
MIRP[min,black] cvt_7 6    ;Move Indirect Relative Point
                           #--- PUSHB_1   18        ;PUSH Bytes
SHP[rp2]        18         ;SHift Point using reference point
                           #--- PUSHB_1   8         ;PUSH Bytes
MDAP[rnd]       8          ;Move Direct Absolute Point
                           #--- PUSHB_1   16        ;PUSH Bytes
SHP[rp1]        16         ;SHift Point using reference point
                           #--- PUSHB_2   11 7      ;PUSH Bytes
MIRP[min,black] cvt_7 11   ;Move Indirect Relative Point
                           #--- PUSHB_1   14        ;PUSH Bytes
SHP[rp2]        14         ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   20        ;PUSH Bytes
MDAP[rnd]       20         ;Move Direct Absolute Point
                           #--- PUSHB_1   4         ;PUSH Bytes
MDRP[rp0,rnd,white] 4          ;Move Direct Relative Point
                           #--- PUSHB_2   7 11      ;PUSH Bytes
SHP[rp2]        11         ;SHift Point using reference point
SHP[rp2]        7          ;SHift Point using reference point
                           #--- PUSHB_5   1 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 1 ;CALL function
                           #--- PUSHB_2   13 17     ;PUSH Bytes
SHP[rp2]        17         ;SHift Point using reference point
SHP[rp2]        13         ;SHift Point using reference point
                           #--- PUSHB_2   21 1      ;PUSH Bytes
CALL            1 21       ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'degree': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   12 2 0    ;PUSH Bytes
CALL            0 2 12     ;CALL function
                           #--- PUSHB_2   0 8       ;PUSH Bytes
MIRP[min,black] cvt_8 0    ;Move Indirect Relative Point
                           #--- PUSHB_1   18        ;PUSH Bytes
MDAP[rnd]       18         ;Move Direct Absolute Point
                           #--- PUSHB_2   6 8       ;PUSH Bytes
MIRP[min,black] cvt_8 6    ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   24        ;PUSH Bytes
MDAP[rnd]       24         ;Move Direct Absolute Point
                           #--- PUSHB_1   3         ;PUSH Bytes
MDRP[rp0,rnd,white] 3          ;Move Direct Relative Point
                           #--- PUSHB_5   21 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 21 ;CALL function
                           #--- PUSHB_1   21        ;PUSH Bytes
SRP0            21         ;Set Reference Point 0
                           #--- PUSHB_2   15 1      ;PUSH Bytes
CALL            1 15       ;CALL function
                           #--- PUSHB_5   9 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 9 ;CALL function
                           #--- PUSHB_2   25 1      ;PUSH Bytes
CALL            1 25       ;CALL function
                           #--- PUSHB_2   15 21     ;PUSH Bytes
SRP1            21         ;Set Reference Point 1
SRP2            15         ;Set Reference Point 2
                           #--- PUSHB_2   6 0       ;PUSH Bytes
IP              0          ;Interpolate Point
IP              6          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   18 12     ;PUSH Bytes
SRP1            12         ;Set Reference Point 1
SRP2            18         ;Set Reference Point 2
                           #--- PUSHB_2   9 3       ;PUSH Bytes
IP              3          ;Interpolate Point
IP              9          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'desc.uni0E0D': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   12        ;PUSH Bytes
MDAP[rnd]       12         ;Move Direct Absolute Point
                           #--- PUSHB_5   23 8 0 66 4 ;PUSH Bytes
CALL            4 66 0 8 23 ;CALL function
                           #--- PUSHB_1   6         ;PUSH Bytes
MDAP[rnd]       6          ;Move Direct Absolute Point
                           #--- PUSHB_5   18 7 0 71 4 ;PUSH Bytes
CALL            4 71 0 7 18 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   30        ;PUSH Bytes
MDAP[rnd]       30         ;Move Direct Absolute Point
                           #--- PUSHB_1   15        ;PUSH Bytes
MDRP[rp0,rnd,white] 15         ;Move Direct Relative Point
                           #--- PUSHB_5   9 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 9 ;CALL function
                           #--- PUSHB_1   9         ;PUSH Bytes
SRP0            9          ;Set Reference Point 0
                           #--- PUSHB_2   3 1       ;PUSH Bytes
CALL            1 3        ;CALL function
                           #--- PUSHB_5   21 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 21 ;CALL function
                           #--- PUSHB_2   31 1      ;PUSH Bytes
CALL            1 31       ;CALL function
                           #--- PUSHB_2   3 9       ;PUSH Bytes
SRP1            9          ;Set Reference Point 1
SRP2            3          ;Set Reference Point 2
                           #--- PUSHB_1   18        ;PUSH Bytes
IP              18         ;Interpolate Point
                           #--- PUSHB_1   21        ;PUSH Bytes
SRP1            21         ;Set Reference Point 1
                           #--- PUSHB_2   12 23     ;PUSH Bytes
IP              23         ;Interpolate Point
IP              12         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   6 23      ;PUSH Bytes
SRP1            23         ;Set Reference Point 1
SRP2            6          ;Set Reference Point 2
                           #--- PUSHB_4   3 9 15 21 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              21 15 9 3  ;Interpolate Point
                           #--- PUSHB_1   18        ;PUSH Bytes
SRP1            18         ;Set Reference Point 1
                           #--- PUSHB_2   26 27     ;PUSH Bytes
IP              27         ;Interpolate Point
IP              26         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'desc.uni0E10': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   8         ;PUSH Bytes
MDAP[rnd]       8          ;Move Direct Absolute Point
                           #--- PUSHB_2   0 3       ;PUSH Bytes
SHP[rp1]        3          ;SHift Point using reference point
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_2   51 7      ;PUSH Bytes
MIRP[min,black] cvt_7 51   ;Move Indirect Relative Point
                           #--- PUSHB_1   23        ;PUSH Bytes
SHP[rp2]        23         ;SHift Point using reference point
                           #--- PUSHB_1   55        ;PUSH Bytes
MDAP[rnd]       55         ;Move Direct Absolute Point
                           #--- PUSHB_1   27        ;PUSH Bytes
SHP[rp1]        27         ;SHift Point using reference point
                           #--- PUSHB_2   14 7      ;PUSH Bytes
MIRP[min,black] cvt_7 14   ;Move Indirect Relative Point
                           #--- PUSHB_5   39 7 0 40 4 ;PUSH Bytes
CALL            4 40 0 7 39 ;CALL function
                           #--- PUSHB_1   45        ;PUSH Bytes
MDAP[rnd]       45         ;Move Direct Absolute Point
                           #--- PUSHB_5   35 7 0 40 4 ;PUSH Bytes
CALL            4 40 0 7 35 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   61        ;PUSH Bytes
MDAP[rnd]       61         ;Move Direct Absolute Point
                           #--- PUSHB_1   11        ;PUSH Bytes
MDRP[rp0,rnd,white] 11         ;Move Direct Relative Point
                           #--- PUSHB_5   58 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 58 ;CALL function
                           #--- PUSHB_1   58        ;PUSH Bytes
SRP0            58         ;Set Reference Point 0
                           #--- PUSHB_2   32 1      ;PUSH Bytes
CALL            1 32       ;CALL function
                           #--- PUSHB_5   48 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 48 ;CALL function
                           #--- PUSHB_1   48        ;PUSH Bytes
SRP0            48         ;Set Reference Point 0
                           #--- PUSHB_2   42 1      ;PUSH Bytes
CALL            1 42       ;CALL function
                           #--- PUSHB_5   38 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 38 ;CALL function
                           #--- PUSHB_1   38        ;PUSH Bytes
SRP0            38         ;Set Reference Point 0
                           #--- PUSHB_5   26 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 26 ;CALL function
                           #--- PUSHB_1   26        ;PUSH Bytes
MDAP[rnd]       26         ;Move Direct Absolute Point
                           #--- PUSHB_2   62 1      ;PUSH Bytes
CALL            1 62       ;CALL function
                           #--- PUSHB_2   32 58     ;PUSH Bytes
SRP1            58         ;Set Reference Point 1
SRP2            32         ;Set Reference Point 2
                           #--- PUSHB_6   4 8 14 21 19 53 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              53 19 21 14 8 4 ;Interpolate Point
                           #--- PUSHB_1   48        ;PUSH Bytes
SRP1            48         ;Set Reference Point 1
                           #--- PUSHB_2   23 24     ;PUSH Bytes
IP              24         ;Interpolate Point
IP              23         ;Interpolate Point
                           #--- PUSHB_1   26        ;PUSH Bytes
SRP2            26         ;Set Reference Point 2
                           #--- PUSHB_7   2 1 25 29 35 39 45 ;PUSH Bytes
                           #--- DEPTH     #7        ;DEPTH of the stack
SLOOP           7          ;Set LOOP variable
IP              45 39 35 29 25 1 2 ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   51 8      ;PUSH Bytes
SRP1            8          ;Set Reference Point 1
SRP2            51         ;Set Reference Point 2
                           #--- PUSHB_3   2 6 26    ;PUSH Bytes
IP              26         ;Interpolate Point
IP              6          ;Interpolate Point
IP              2          ;Interpolate Point
                           #--- PUSHB_1   55        ;PUSH Bytes
SRP1            55         ;Set Reference Point 1
                           #--- PUSHB_6   21 11 24 25 53 58 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              58 53 25 24 11 21 ;Interpolate Point
                           #--- PUSHB_1   39        ;PUSH Bytes
SRP2            39         ;Set Reference Point 2
                           #--- PUSHB_2   19 16     ;PUSH Bytes
IP              16         ;Interpolate Point
IP              19         ;Interpolate Point
                           #--- PUSHB_2   45 14     ;PUSH Bytes
SRP1            14         ;Set Reference Point 1
SRP2            45         ;Set Reference Point 2
                           #--- PUSHB_4   32 42 18 48 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              48 18 42 32 ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'dieresis': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   5         ;PUSH Bytes
MDAP[rnd]       5          ;Move Direct Absolute Point
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_2   6 9       ;PUSH Bytes
MIRP[min,black] estemt 6   ;Move Indirect Relative Point
                           #--- PUSHB_1   2         ;PUSH Bytes
SHP[rp2]        2          ;SHift Point using reference point
                           #--- PUSHB_2   6 9       ;PUSH Bytes
MIRP[min,black] estemt 6   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   8         ;PUSH Bytes
MDAP[rnd]       8          ;Move Direct Absolute Point
                           #--- PUSHB_1   5         ;PUSH Bytes
MDRP[rp0,rnd,white] 5          ;Move Direct Relative Point
                           #--- PUSHB_5   4 10 0 30 4 ;PUSH Bytes
CALL            4 30 0 10 4 ;CALL function
                           #--- PUSHB_1   4         ;PUSH Bytes
SRP0            4          ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_5   0 10 0 30 4 ;PUSH Bytes
CALL            4 30 0 10 0 ;CALL function
                           #--- PUSHB_2   9 1       ;PUSH Bytes
CALL            1 9        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'dollar': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   49        ;PUSH Bytes
MDAP[rnd]       49         ;Move Direct Absolute Point
                           #--- PUSHB_1   14        ;PUSH Bytes
MDRP[rp0,rnd,white] 14         ;Move Direct Relative Point
                           #--- PUSHB_5   39 10 0 39 4 ;PUSH Bytes
CALL            4 39 0 10 39 ;CALL function
                           #--- PUSHB_1   5         ;PUSH Bytes
DUP             5          ;DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
SRP1            &_DUP_2    ;Set Reference Point 1
                           #--- PUSHB_5   7 10 0 39 4 ;PUSH Bytes
CALL            4 39 0 10 7 ;CALL function
                           #--- PUSHB_1   39        ;PUSH Bytes
SRP0            39         ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_3   10 17 35  ;PUSH Bytes
SHP[rp2]        35         ;SHift Point using reference point
SHP[rp2]        17         ;SHift Point using reference point
SHP[rp2]        10         ;SHift Point using reference point
                           #--- PUSHB_5   0 10 0 30 4 ;PUSH Bytes
CALL            4 30 0 10 0 ;CALL function
                           #--- PUSHB_3   19 27 42  ;PUSH Bytes
SHP[rp2]        42         ;SHift Point using reference point
SHP[rp2]        27         ;SHift Point using reference point
SHP[rp2]        19         ;SHift Point using reference point
                           #--- PUSHB_1   0         ;PUSH Bytes
SRP0            0          ;Set Reference Point 0
                           #--- PUSHB_2   45 1      ;PUSH Bytes
CALL            1 45       ;CALL function
                           #--- PUSHB_5   31 10 0 47 4 ;PUSH Bytes
CALL            4 47 0 10 31 ;CALL function
                           #--- PUSHB_1   24        ;PUSH Bytes
DUP             24         ;DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
SRP1            &_DUP_2    ;Set Reference Point 1
                           #--- PUSHB_5   23 10 0 30 4 ;PUSH Bytes
CALL            4 30 0 10 23 ;CALL function
                           #--- PUSHB_2   50 1      ;PUSH Bytes
CALL            1 50       ;CALL function
                           #--- PUSHB_2   23 45     ;PUSH Bytes
SRP1            45         ;Set Reference Point 1
SRP2            23         ;Set Reference Point 2
                           #--- PUSHB_1   22        ;PUSH Bytes
IP              22         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'dottedcircle': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   151 4 0   ;PUSH Bytes
CALL            0 4 151    ;CALL function
                           #--- PUSHB_2   157 7     ;PUSH Bytes
MIRP[min,black] cvt_7 157  ;Move Indirect Relative Point
                           #--- PUSHB_1   157       ;PUSH Bytes
SRP0            157        ;Set Reference Point 0
                           #--- PUSHB_1   22        ;PUSH Bytes
DUP             22         ;DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
SRP1            &_DUP_2    ;Set Reference Point 1
                           #--- PUSHB_2   16 7      ;PUSH Bytes
MIRP[min,black] cvt_7 16   ;Move Indirect Relative Point
                           #--- PUSHB_3   25 4 0    ;PUSH Bytes
CALL            0 4 25     ;CALL function
                           #--- PUSHB_3   34 3 0    ;PUSH Bytes
CALL            0 3 34     ;CALL function
                           #--- PUSHB_2   28 7      ;PUSH Bytes
MIRP[min,black] cvt_7 28   ;Move Indirect Relative Point
                           #--- PUSHB_3   154 3 0   ;PUSH Bytes
CALL            0 3 154    ;CALL function
                           #--- PUSHB_3   158 3 0   ;PUSH Bytes
CALL            0 3 158    ;CALL function
                           #--- PUSHB_1   84        ;PUSH Bytes
MDAP[rnd]       84         ;Move Direct Absolute Point
                           #--- PUSHB_2   78 7      ;PUSH Bytes
MIRP[min,black] cvt_7 78   ;Move Indirect Relative Point
                           #--- PUSHB_4   71 78 84 8 ;PUSH Bytes
CALL            8 84 78 71 ;CALL function
                           #--- PUSHB_2   63 7      ;PUSH Bytes
MIRP[min,black] cvt_7 63   ;Move Indirect Relative Point
                           #--- PUSHB_1   95        ;PUSH Bytes
DUP             95         ;DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
SRP1            &_DUP_2    ;Set Reference Point 1
                           #--- PUSHB_2   89 7      ;PUSH Bytes
MIRP[min,black] cvt_7 89   ;Move Indirect Relative Point
                           #--- PUSHB_1   58        ;PUSH Bytes
MDAP[rnd]       58         ;Move Direct Absolute Point
                           #--- PUSHB_2   52 7      ;PUSH Bytes
MIRP[min,black] cvt_7 52   ;Move Indirect Relative Point
                           #--- PUSHB_1   107       ;PUSH Bytes
DUP             107        ;DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
SRP1            &_DUP_2    ;Set Reference Point 1
                           #--- PUSHB_2   101 7     ;PUSH Bytes
MIRP[min,black] cvt_7 101  ;Move Indirect Relative Point
                           #--- PUSHB_1   46        ;PUSH Bytes
MDAP[rnd]       46         ;Move Direct Absolute Point
                           #--- PUSHB_1   121       ;PUSH Bytes
SHP[rp1]        121        ;SHift Point using reference point
                           #--- PUSHB_2   40 7      ;PUSH Bytes
MIRP[min,black] cvt_7 40   ;Move Indirect Relative Point
                           #--- PUSHB_1   113       ;PUSH Bytes
SHP[rp2]        113        ;SHift Point using reference point
                           #--- PUSHB_1   134       ;PUSH Bytes
MDAP[rnd]       134        ;Move Direct Absolute Point
                           #--- PUSHB_1   168       ;PUSH Bytes
SHP[rp1]        168        ;SHift Point using reference point
                           #--- PUSHB_2   128 7     ;PUSH Bytes
MIRP[min,black] cvt_7 128  ;Move Indirect Relative Point
                           #--- PUSHB_1   162       ;PUSH Bytes
SHP[rp2]        162        ;SHift Point using reference point
                           #--- PUSHB_1   146       ;PUSH Bytes
MDAP[rnd]       146        ;Move Direct Absolute Point
                           #--- PUSHB_2   140 7     ;PUSH Bytes
MIRP[min,black] cvt_7 140  ;Move Indirect Relative Point
                           #--- PUSHB_1   10        ;PUSH Bytes
DUP             10         ;DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
SRP1            &_DUP_2    ;Set Reference Point 1
                           #--- PUSHB_2   4 7       ;PUSH Bytes
MIRP[min,black] cvt_7 4    ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   170       ;PUSH Bytes
MDAP[rnd]       170        ;Move Direct Absolute Point
                           #--- PUSHB_1   37        ;PUSH Bytes
MDRP[rp0,rnd,white] 37         ;Move Direct Relative Point
                           #--- PUSHB_5   43 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 43 ;CALL function
                           #--- PUSHB_1   43        ;PUSH Bytes
SRP0            43         ;Set Reference Point 0
                           #--- PUSHB_2   0 11      ;PUSH Bytes
CALL            11 0       ;CALL function
                           #--- PUSHB_1   48        ;PUSH Bytes
SHP[rp2]        48         ;SHift Point using reference point
                           #--- PUSHB_5   7 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 7 ;CALL function
                           #--- PUSHB_1   54        ;PUSH Bytes
SHP[rp2]        54         ;SHift Point using reference point
                           #--- PUSHB_4   166 7 0 8 ;PUSH Bytes
CALL            8 0 7 166  ;CALL function
                           #--- PUSHB_5   160 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 160 ;CALL function
                           #--- PUSHB_1   160       ;PUSH Bytes
MDAP[rnd]       160        ;Move Direct Absolute Point
                           #--- PUSHB_5   166 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 166 ;CALL function
                           #--- PUSHB_1   7         ;PUSH Bytes
SRP0            7          ;Set Reference Point 0
                           #--- PUSHB_2   59 1      ;PUSH Bytes
CALL            1 59       ;CALL function
                           #--- PUSHB_5   67 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 67 ;CALL function
                           #--- PUSHB_1   13        ;PUSH Bytes
DUP             13         ;DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
SRP1            &_DUP_2    ;Set Reference Point 1
                           #--- PUSHB_5   19 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 19 ;CALL function
                           #--- PUSHB_1   67        ;PUSH Bytes
SRP0            67         ;Set Reference Point 0
                           #--- PUSHB_2   75 1      ;PUSH Bytes
CALL            1 75       ;CALL function
                           #--- PUSHB_1   24        ;PUSH Bytes
SHP[rp2]        24         ;SHift Point using reference point
                           #--- PUSHB_5   81 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 81 ;CALL function
                           #--- PUSHB_1   30        ;PUSH Bytes
SHP[rp2]        30         ;SHift Point using reference point
                           #--- PUSHB_1   81        ;PUSH Bytes
SRP0            81         ;Set Reference Point 0
                           #--- PUSHB_2   147 1     ;PUSH Bytes
CALL            1 147      ;CALL function
                           #--- PUSHB_5   154 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 154 ;CALL function
                           #--- PUSHB_1   154       ;PUSH Bytes
SRP0            154        ;Set Reference Point 0
                           #--- PUSHB_2   137 1     ;PUSH Bytes
CALL            1 137      ;CALL function
                           #--- PUSHB_5   143 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 143 ;CALL function
                           #--- PUSHB_4   92 143 137 8 ;PUSH Bytes
CALL            8 137 143 92 ;CALL function
                           #--- PUSHB_5   85 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 85 ;CALL function
                           #--- PUSHB_1   85        ;PUSH Bytes
MDAP[rnd]       85         ;Move Direct Absolute Point
                           #--- PUSHB_5   92 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 92 ;CALL function
                           #--- PUSHB_1   137       ;PUSH Bytes
SRP0            137        ;Set Reference Point 0
                           #--- PUSHB_1   97        ;PUSH Bytes
DUP             97         ;DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
SRP1            &_DUP_2    ;Set Reference Point 1
                           #--- PUSHB_5   104 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 104 ;CALL function
                           #--- PUSHB_1   143       ;PUSH Bytes
SRP0            143        ;Set Reference Point 0
                           #--- PUSHB_2   109 11    ;PUSH Bytes
CALL            11 109     ;CALL function
                           #--- PUSHB_5   117 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 117 ;CALL function
                           #--- PUSHB_2   171 1     ;PUSH Bytes
CALL            1 171      ;CALL function
                           #--- PUSHB_2   43 160    ;PUSH Bytes
SRP1            160        ;Set Reference Point 1
SRP2            43         ;Set Reference Point 2
                           #--- PUSHB_4   40 46 163 169 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              169 163 46 40 ;Interpolate Point
                           #--- PUSHB_2   7 166     ;PUSH Bytes
SRP1            166        ;Set Reference Point 1
SRP2            7          ;Set Reference Point 2
                           #--- PUSHB_4   4 10 52 58 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              58 52 10 4 ;Interpolate Point
                           #--- PUSHB_2   67 13     ;PUSH Bytes
SRP1            13         ;Set Reference Point 1
SRP2            67         ;Set Reference Point 2
                           #--- PUSHB_3   22 63 71  ;PUSH Bytes
IP              71         ;Interpolate Point
IP              63         ;Interpolate Point
IP              22         ;Interpolate Point
                           #--- PUSHB_1   19        ;PUSH Bytes
SRP1            19         ;Set Reference Point 1
                           #--- PUSHB_1   16        ;PUSH Bytes
IP              16         ;Interpolate Point
                           #--- PUSHB_2   81 75     ;PUSH Bytes
SRP1            75         ;Set Reference Point 1
SRP2            81         ;Set Reference Point 2
                           #--- PUSHB_2   28 34     ;PUSH Bytes
IP              34         ;Interpolate Point
IP              28         ;Interpolate Point
                           #--- PUSHB_2   85 147    ;PUSH Bytes
SRP1            147        ;Set Reference Point 1
SRP2            85         ;Set Reference Point 2
                           #--- PUSHB_1   157       ;PUSH Bytes
IP              157        ;Interpolate Point
                           #--- PUSHB_1   154       ;PUSH Bytes
SRP1            154        ;Set Reference Point 1
                           #--- PUSHB_2   95 151    ;PUSH Bytes
IP              151        ;Interpolate Point
IP              95         ;Interpolate Point
                           #--- PUSHB_1   92        ;PUSH Bytes
SRP2            92         ;Set Reference Point 2
                           #--- PUSHB_1   89        ;PUSH Bytes
IP              89         ;Interpolate Point
                           #--- PUSHB_1   97        ;PUSH Bytes
SRP1            97         ;Set Reference Point 1
                           #--- PUSHB_1   146       ;PUSH Bytes
IP              146        ;Interpolate Point
                           #--- PUSHB_1   143       ;PUSH Bytes
SRP2            143        ;Set Reference Point 2
                           #--- PUSHB_4   107 124 125 140 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              140 125 124 107 ;Interpolate Point
                           #--- PUSHB_1   104       ;PUSH Bytes
SRP1            104        ;Set Reference Point 1
                           #--- PUSHB_2   101 134   ;PUSH Bytes
IP              134        ;Interpolate Point
IP              101        ;Interpolate Point
                           #--- PUSHB_1   117       ;PUSH Bytes
SRP2            117        ;Set Reference Point 2
                           #--- PUSHB_4   113 121 128 130 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              130 128 121 113 ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   95 84     ;PUSH Bytes
SRP1            84         ;Set Reference Point 1
SRP2            95         ;Set Reference Point 2
                           #--- PUSHB_2   74 81     ;PUSH Bytes
IP              81         ;Interpolate Point
IP              74         ;Interpolate Point
                           #--- PUSHB_1   71        ;PUSH Bytes
SRP1            71         ;Set Reference Point 1
                           #--- PUSHB_1   75        ;PUSH Bytes
IP              75         ;Interpolate Point
                           #--- PUSHB_1   78        ;PUSH Bytes
SRP2            78         ;Set Reference Point 2
                           #--- PUSHB_2   85 92     ;PUSH Bytes
IP              92         ;Interpolate Point
IP              85         ;Interpolate Point
                           #--- PUSHB_1   89        ;PUSH Bytes
SRP1            89         ;Set Reference Point 1
                           #--- PUSHB_2   67 59     ;PUSH Bytes
IP              59         ;Interpolate Point
IP              67         ;Interpolate Point
                           #--- PUSHB_2   101 58    ;PUSH Bytes
SRP1            58         ;Set Reference Point 1
SRP2            101        ;Set Reference Point 2
                           #--- PUSHB_4   49 55 97 104 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              104 97 55 49 ;Interpolate Point
                           #--- PUSHB_2   40 46     ;PUSH Bytes
SRP1            46         ;Set Reference Point 1
SRP2            40         ;Set Reference Point 2
                           #--- PUSHB_2   109 117   ;PUSH Bytes
IP              117        ;Interpolate Point
IP              109        ;Interpolate Point
                           #--- PUSHB_2   4 146     ;PUSH Bytes
SRP1            146        ;Set Reference Point 1
SRP2            4          ;Set Reference Point 2
                           #--- PUSHB_4   0 7 137 143 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              143 137 7 0 ;Interpolate Point
                           #--- PUSHB_2   34 157    ;PUSH Bytes
SRP1            157        ;Set Reference Point 1
SRP2            34         ;Set Reference Point 2
                           #--- PUSHB_2   19 12     ;PUSH Bytes
IP              12         ;Interpolate Point
IP              19         ;Interpolate Point
                           #--- PUSHB_1   16        ;PUSH Bytes
SRP1            16         ;Set Reference Point 1
                           #--- PUSHB_4   13 24 31 147 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              147 31 24 13 ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'e': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   4 1 0     ;PUSH Bytes
CALL            0 1 4      ;CALL function
                           #--- PUSHB_2   18 6      ;PUSH Bytes
MIRP[min,black] estemtc 18 ;Move Indirect Relative Point
                           #--- PUSHB_3   18 4 10   ;PUSH Bytes
CALL            10 4 18    ;CALL function
                           #--- PUSHB_4   64 18 1 9 ;PUSH Bytes
CALL            9 1 18 64  ;CALL function
                           #--- PUSHB_3   10 3 0    ;PUSH Bytes
CALL            0 3 10     ;CALL function
                           #--- PUSHB_2   25 6      ;PUSH Bytes
MIRP[min,black] estemtc 25 ;Move Indirect Relative Point
                           #--- PUSHB_5   21 15 4 10 13 ;PUSH Bytes
CALL            13 10 4 15 21 ;CALL function
                           #--- PUSHB_2   21 9      ;PUSH Bytes
MIRP[min,black] estemt 21  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   28        ;PUSH Bytes
#MDAP[rnd]       28         ;Move Direct Absolute Point
#                           #--- PUSHB_1   7         ;PUSH Bytes
#MDRP[rp0,rnd,white] 7          ;Move Direct Relative Point
#                           #--- PUSHB_2   15 10     ;PUSH Bytes
#MIRP[min,black] estemw 15  ;Move Indirect Relative Point
#                           #--- PUSHB_1   21        ;PUSH Bytes
#SHP[rp2]        21         ;SHift Point using reference point
#                           #--- PUSHB_1   15        ;PUSH Bytes
#SRP0            15         ;Set Reference Point 0
#                           #--- PUSHB_2   22 1      ;PUSH Bytes
#CALL            1 22       ;CALL function
#                           #--- PUSHB_2   13 10     ;PUSH Bytes
#MIRP[min,black] estemw 13  ;Move Indirect Relative Point
#                           #--- PUSHB_1   1         ;PUSH Bytes
#SHP[rp2]        1          ;SHift Point using reference point
#                           #--- PUSHB_2   29 1      ;PUSH Bytes
#CALL            1 29       ;CALL function
#                           #--- PUSHB_2   22 15     ;PUSH Bytes
#SRP1            15         ;Set Reference Point 1
#SRP2            22         ;Set Reference Point 2
#                           #--- PUSHB_2   0 4       ;PUSH Bytes
#IP              4          ;Interpolate Point
#IP              0          ;Interpolate Point
u_x2(28,7,'estemwc',(15,21), (22,0),'estemw',(14,1),29)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   21 15     ;PUSH Bytes
SRP1            15         ;Set Reference Point 1
SRP2            21         ;Set Reference Point 2
                           #--- PUSHB_1   7         ;PUSH Bytes
IP              7          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'eight': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_2   36 9      ;PUSH Bytes
MIRP[min,black] estemt 36  ;Move Indirect Relative Point
                           #--- PUSHB_3   12 5 0    ;PUSH Bytes
CALL            0 5 12     ;CALL function
                           #--- PUSHB_2   30 9      ;PUSH Bytes
MIRP[min,black] estemt 30  ;Move Indirect Relative Point
                           #--- PUSHB_3   24 2 0    ;PUSH Bytes
CALL            0 2 24     ;CALL function
                           #--- PUSHB_5   42 6 0 23 4 ;PUSH Bytes
CALL            4 23 0 6 42 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   48        ;PUSH Bytes
#MDAP[rnd]       48         ;Move Direct Absolute Point
#                           #--- PUSHB_1   3         ;PUSH Bytes
#MDRP[rp0,rnd,white] 3          ;Move Direct Relative Point
#                           #--- PUSHB_2   45 10     ;PUSH Bytes
#MIRP[min,black] estemw 45  ;Move Indirect Relative Point
#                           #--- PUSHB_1   9         ;PUSH Bytes
#DUP             9          ;DUPlicate top stack element
#MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
#SRP1            &_DUP_2    ;Set Reference Point 1
#                           #--- PUSHB_2   33 10     ;PUSH Bytes
#MIRP[min,black] estemw 33  ;Move Indirect Relative Point
#                           #--- PUSHB_1   45        ;PUSH Bytes
#SRP0            45         ;Set Reference Point 0
#                           #--- PUSHB_2   39 1      ;PUSH Bytes
#CALL            1 39       ;CALL function
#                           #--- PUSHB_2   21 10     ;PUSH Bytes
#MIRP[min,black] estemw 21  ;Move Indirect Relative Point
#                           #--- PUSHB_1   27        ;PUSH Bytes
#DUP             27         ;DUPlicate top stack element
#MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
#SRP1            &_DUP_2    ;Set Reference Point 1
#                           #--- PUSHB_2   15 10     ;PUSH Bytes
#MIRP[min,black] estemw 15  ;Move Indirect Relative Point
#                           #--- PUSHB_2   49 1      ;PUSH Bytes
#CALL            1 49       ;CALL function
#                           #--- PUSHB_2   33 45     ;PUSH Bytes
#SRP1            45         ;Set Reference Point 1
#SRP2            33         ;Set Reference Point 2
#                           #--- PUSHB_1   6         ;PUSH Bytes
#IP              6          ;Interpolate Point
#                           #--- PUSHB_1   27        ;PUSH Bytes
#SRP1            27         ;Set Reference Point 1
#                           #--- PUSHB_4   12 0 36 42 ;PUSH Bytes
#                           #--- DEPTH     #4        ;DEPTH of the stack
#SLOOP           4          ;Set LOOP variable
#IP              42 36 0 12 ;Interpolate Point
#                           #--- PUSHB_1   39        ;PUSH Bytes
#SRP2            39         ;Set Reference Point 2
#                           #--- PUSHB_1   18        ;PUSH Bytes
#IP              18         ;Interpolate Point
u_x2(48, 3,'estemw',45, 39,'estemw',21, 49)
srp0    3
mdrp[rp0,grey]   9
mirp[min,black] estemw 33
srp0    39
mdrp[rp0,grey]  27
mirp[min,black] estemw 15
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   42 36     ;PUSH Bytes
SRP1            36         ;Set Reference Point 1
SRP2            42         ;Set Reference Point 2
                           #--- PUSHB_2   3 21      ;PUSH Bytes
IP              21         ;Interpolate Point
IP              3          ;Interpolate Point
                           #--- PUSHB_1   24        ;PUSH Bytes
SRP1            24         ;Set Reference Point 1
                           #--- PUSHB_2   18 6      ;PUSH Bytes
IP              6          ;Interpolate Point
IP              18         ;Interpolate Point
                           #--- PUSHB_1   30        ;PUSH Bytes
SRP2            30         ;Set Reference Point 2
                           #--- PUSHB_2   15 9      ;PUSH Bytes
IP              9          ;Interpolate Point
IP              15         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'ellipsis': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   9 1 0     ;PUSH Bytes
CALL            0 1 9      ;CALL function
                           #--- PUSHB_2   0 4       ;PUSH Bytes
SHP[rp1]        4          ;SHift Point using reference point
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_2   10 6      ;PUSH Bytes
MIRP[min,black] estemtc 10 ;Move Indirect Relative Point
                           #--- PUSHB_2   2 6       ;PUSH Bytes
SHP[rp2]        6          ;SHift Point using reference point
SHP[rp2]        2          ;SHift Point using reference point
                           #--- PUSHB_3   9 1 0     ;PUSH Bytes
CALL            0 1 9      ;CALL function
                           #--- PUSHB_2   10 6      ;PUSH Bytes
MIRP[min,black] estemtc 10 ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   12        ;PUSH Bytes
MDAP[rnd]       12         ;Move Direct Absolute Point
                           #--- PUSHB_1   9         ;PUSH Bytes
MDRP[rp0,rnd,white] 9          ;Move Direct Relative Point
                           #--- PUSHB_5   8 10 0 30 4 ;PUSH Bytes
CALL            4 30 0 10 8 ;CALL function
                           #--- PUSHB_1   8         ;PUSH Bytes
SRP0            8          ;Set Reference Point 0
                           #--- PUSHB_2   5 1       ;PUSH Bytes
CALL            1 5        ;CALL function
                           #--- PUSHB_5   4 10 0 30 4 ;PUSH Bytes
CALL            4 30 0 10 4 ;CALL function
                           #--- PUSHB_1   4         ;PUSH Bytes
SRP0            4          ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_5   0 10 0 30 4 ;PUSH Bytes
CALL            4 30 0 10 0 ;CALL function
                           #--- PUSHB_2   13 1      ;PUSH Bytes
CALL            1 13       ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'emdash': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   1         ;PUSH Bytes
MDAP[rnd]       1          ;Move Direct Absolute Point
                           #--- PUSHB_5   2 6 0 42 4 ;PUSH Bytes
CALL            4 42 0 6 2 ;CALL function
                           #--- PUSHB_5   2 6 0 42 4 ;PUSH Bytes
CALL            4 42 0 6 2 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   4         ;PUSH Bytes
MDAP[rnd]       4          ;Move Direct Absolute Point
                           #--- PUSHB_2   5 1       ;PUSH Bytes
CALL            1 5        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'endash': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   1         ;PUSH Bytes
MDAP[rnd]       1          ;Move Direct Absolute Point
                           #--- PUSHB_2   2 6       ;PUSH Bytes
MIRP[min,black] estemtc 2  ;Move Indirect Relative Point
                           #--- PUSHB_2   2 6       ;PUSH Bytes
MIRP[min,black] estemtc 2  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   4         ;PUSH Bytes
MDAP[rnd]       4          ;Move Direct Absolute Point
                           #--- PUSHB_2   5 1       ;PUSH Bytes
CALL            1 5        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'enspace': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   13 1 0    ;PUSH Bytes
CALL            0 1 13     ;CALL function
                           #--- PUSHB_2   47 9      ;PUSH Bytes
MIRP[min,black] estemt 47  ;Move Indirect Relative Point
                           #--- PUSHB_3   33 1 0    ;PUSH Bytes
CALL            0 1 33     ;CALL function
                           #--- PUSHB_2   0 8       ;PUSH Bytes
MIRP[min,black] cvt_8 0    ;Move Indirect Relative Point
                           #--- PUSHB_3   49 4 0    ;PUSH Bytes
CALL            0 4 49     ;CALL function
                           #--- PUSHB_3   43 4 0    ;PUSH Bytes
CALL            0 4 43     ;CALL function
                           #--- PUSHB_2   17 6      ;PUSH Bytes
MIRP[min,black] estemtc 17 ;Move Indirect Relative Point
                           #--- PUSHB_5   6 27 33 43 13 ;PUSH Bytes
CALL            13 43 33 27 6 ;CALL function
                           #--- PUSHB_2   6 8       ;PUSH Bytes
MIRP[min,black] cvt_8 6    ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   51        ;PUSH Bytes
MDAP[rnd]       51         ;Move Direct Absolute Point
                           #--- PUSHB_1   37        ;PUSH Bytes
MDRP[rp0,rnd,white] 37         ;Move Direct Relative Point
                           #--- PUSHB_2   25 10     ;PUSH Bytes
MIRP[min,black] estemw 25  ;Move Indirect Relative Point
                           #--- PUSHB_1   9         ;PUSH Bytes
SHP[rp2]        9          ;SHift Point using reference point
                           #--- PUSHB_1   25        ;PUSH Bytes
SRP0            25         ;Set Reference Point 0
                           #--- PUSHB_2   3 1       ;PUSH Bytes
CALL            1 3        ;CALL function
                           #--- PUSHB_5   30 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 30 ;CALL function
                           #--- PUSHB_1   30        ;PUSH Bytes
SRP0            30         ;Set Reference Point 0
                           #--- PUSHB_2   13 1      ;PUSH Bytes
CALL            1 13       ;CALL function
                           #--- PUSHB_2   47 10     ;PUSH Bytes
MIRP[min,black] estemw 47  ;Move Indirect Relative Point
                           #--- PUSHB_1   47        ;PUSH Bytes
SRP0            47         ;Set Reference Point 0
                           #--- PUSHB_2   48 1      ;PUSH Bytes
CALL            1 48       ;CALL function
                           #--- PUSHB_2   12 10     ;PUSH Bytes
MIRP[min,black] estemw 12  ;Move Indirect Relative Point
                           #--- PUSHB_2   52 1      ;PUSH Bytes
CALL            1 52       ;CALL function
                           #--- PUSHB_2   25 37     ;PUSH Bytes
SRP1            37         ;Set Reference Point 1
SRP2            25         ;Set Reference Point 2
                           #--- PUSHB_2   20 39     ;PUSH Bytes
IP              39         ;Interpolate Point
IP              20         ;Interpolate Point
                           #--- PUSHB_1   3         ;PUSH Bytes
SRP1            3          ;Set Reference Point 1
                           #--- PUSHB_5   0 6 21 27 33 ;PUSH Bytes
                           #--- DEPTH     #5        ;DEPTH of the stack
SLOOP           5          ;Set LOOP variable
IP              33 27 21 6 0 ;Interpolate Point
                           #--- PUSHB_1   30        ;PUSH Bytes
SRP2            30         ;Set Reference Point 2
                           #--- PUSHB_2   17 43     ;PUSH Bytes
IP              43         ;Interpolate Point
IP              17         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   47 0      ;PUSH Bytes
SRP1            0          ;Set Reference Point 1
SRP2            47         ;Set Reference Point 2
                           #--- PUSHB_3   3 9 30    ;PUSH Bytes
IP              30         ;Interpolate Point
IP              9          ;Interpolate Point
IP              3          ;Interpolate Point
                           #--- PUSHB_2   27 6      ;PUSH Bytes
SRP1            6          ;Set Reference Point 1
SRP2            27         ;Set Reference Point 2
                           #--- PUSHB_1   25        ;PUSH Bytes
IP              25         ;Interpolate Point
                           #--- PUSHB_1   17        ;PUSH Bytes
SRP1            17         ;Set Reference Point 1
                           #--- PUSHB_3   22 39 40  ;PUSH Bytes
IP              40         ;Interpolate Point
IP              39         ;Interpolate Point
IP              22         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'exclamdbl': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   1         ;PUSH Bytes
MDAP[rnd]       1          ;Move Direct Absolute Point
                           #--- PUSHB_2   2 7       ;PUSH Bytes
MIRP[min,black] cvt_7 2    ;Move Indirect Relative Point
                           #--- PUSHB_2   2 7       ;PUSH Bytes
MIRP[min,black] cvt_7 2    ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   4         ;PUSH Bytes
MDAP[rnd]       4          ;Move Direct Absolute Point
                           #--- PUSHB_2   5 1       ;PUSH Bytes
CALL            1 5        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'f': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_3   8 5 0     ;PUSH Bytes
CALL            0 5 8      ;CALL function
                           #--- PUSHB_2   13 9      ;PUSH Bytes
MIRP[min,black] estemt 13  ;Move Indirect Relative Point
                           #--- PUSHB_5   3 2 0 8 13 ;PUSH Bytes
CALL            13 8 0 2 3 ;CALL function
                           #--- PUSHB_1   19        ;PUSH Bytes
SHP[rp1]        19         ;SHift Point using reference point
                           #--- PUSHB_2   3 9       ;PUSH Bytes
MIRP[min,black] estemt 3   ;Move Indirect Relative Point
                           #--- PUSHB_1   17        ;PUSH Bytes
SHP[rp2]        17         ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   22        ;PUSH Bytes
#MDAP[rnd]       22         ;Move Direct Absolute Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#MDRP[rp0,rnd,white] 0          ;Move Direct Relative Point
#                           #--- PUSHB_1   4         ;PUSH Bytes
#SHP[rp2]        4          ;SHift Point using reference point
#                           #--- PUSHB_2   21 10     ;PUSH Bytes
#MIRP[min,black] estemw 21  ;Move Indirect Relative Point
#                           #--- PUSHB_1   16        ;PUSH Bytes
#SHP[rp2]        16         ;SHift Point using reference point
#                           #--- PUSHB_3   21 0 10   ;PUSH Bytes
#CALL            10 0 21    ;CALL function
#                           #--- PUSHB_4   64 21 19 9 ;PUSH Bytes
#CALL            9 19 21 64 ;CALL function
#                           #--- PUSHB_3   0 21 10   ;PUSH Bytes
#CALL            10 21 0    ;CALL function
#                           #--- PUSHB_4   64 0 2 9  ;PUSH Bytes
#CALL            9 2 0 64   ;CALL function
#                           #--- PUSHB_2   23 1      ;PUSH Bytes
#CALL            1 23       ;CALL function
u_x1(22, (0,4),'estemw',(21,17),23)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   13 3      ;PUSH Bytes
SRP1            3          ;Set Reference Point 1
SRP2            13         ;Set Reference Point 2
                           #--- PUSHB_1   11        ;PUSH Bytes
IP              11         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'five': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   28 1 0    ;PUSH Bytes
CALL            0 1 28     ;CALL function
                           #--- PUSHB_2   4 6       ;PUSH Bytes
MIRP[min,black] estemtc 4  ;Move Indirect Relative Point
                           #--- PUSHB_3   4 28 10   ;PUSH Bytes
CALL            10 28 4    ;CALL function
                           #--- PUSHB_4   64 4 0 9  ;PUSH Bytes
CALL            9 0 4 64   ;CALL function
                           #--- PUSHB_3   15 5 0    ;PUSH Bytes
CALL            0 5 15     ;CALL function
                           #--- PUSHB_2   18 9      ;PUSH Bytes
MIRP[min,black] estemt 18  ;Move Indirect Relative Point
                           #--- PUSHB_5   22 10 28 15 13 ;PUSH Bytes
CALL            13 15 28 10 22 ;CALL function
                           #--- PUSHB_2   22 6      ;PUSH Bytes
MIRP[min,black] estemtc 22 ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   31        ;PUSH Bytes
#MDAP[rnd]       31         ;Move Direct Absolute Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#MDRP[rp0,rnd,white] 0          ;Move Direct Relative Point
#                           #--- PUSHB_2   1 10      ;PUSH Bytes
#MIRP[min,black] estemw 1   ;Move Indirect Relative Point
#                           #--- PUSHB_1   1         ;PUSH Bytes
#SRP0            1          ;Set Reference Point 0
#                           #--- PUSHB_2   7 1       ;PUSH Bytes
#CALL            1 7        ;CALL function
#                           #--- PUSHB_2   25 10     ;PUSH Bytes
#MIRP[min,black] estemw 25  ;Move Indirect Relative Point
#                           #--- PUSHB_2   32 1      ;PUSH Bytes
#CALL            1 32       ;CALL function
#                           #--- PUSHB_2   1 0       ;PUSH Bytes
#SRP1            0          ;Set Reference Point 1
#SRP2            1          ;Set Reference Point 2
#                           #--- PUSHB_2   14 15     ;PUSH Bytes
#IP              15         ;Interpolate Point
#IP              14         ;Interpolate Point
#                           #--- PUSHB_1   7         ;PUSH Bytes
#SRP1            7          ;Set Reference Point 1
#                           #--- PUSHB_5   13 18 19 22 28 ;PUSH Bytes
#                           #--- DEPTH     #5        ;DEPTH of the stack
#SLOOP           5          ;Set LOOP variable
#IP              28 22 19 18 13 ;Interpolate Point
#                           #--- PUSHB_1   25        ;PUSH Bytes
#SRP2            25         ;Set Reference Point 2
#                           #--- PUSHB_2   16 17     ;PUSH Bytes
#IP              17         ;Interpolate Point
#IP              16         ;Interpolate Point
u_x2(31, 0,'estemw',1, 7,'estemwc',25, 32)
srp0    0
mdrp[rp0,grey]  14
mdrp[grey]  19
srp0    25
mdrp[grey]  17
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   10 4      ;PUSH Bytes
SRP1            4          ;Set Reference Point 1
SRP2            10         ;Set Reference Point 2
                           #--- PUSHB_3   13 14 25  ;PUSH Bytes
IP              25         ;Interpolate Point
IP              14         ;Interpolate Point
IP              13         ;Interpolate Point
                           #--- PUSHB_1   22        ;PUSH Bytes
SRP1            22         ;Set Reference Point 1
                           #--- PUSHB_1   19        ;PUSH Bytes
IP              19         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'four': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_3   4 5 0     ;PUSH Bytes
CALL            0 5 4      ;CALL function
                           #--- PUSHB_5   2 13 0 4 13 ;PUSH Bytes
CALL            13 4 0 13 2 ;CALL function
                           #--- PUSHB_1   6         ;PUSH Bytes
SHP[rp1]        6          ;SHift Point using reference point
                           #--- PUSHB_2   2 9       ;PUSH Bytes
MIRP[min,black] estemt 2   ;Move Indirect Relative Point
                           #--- PUSHB_1   8         ;PUSH Bytes
SHP[rp2]        8          ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   14        ;PUSH Bytes
#MDAP[rnd]       14         ;Move Direct Absolute Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#MDRP[rp0,rnd,white] 0          ;Move Direct Relative Point
#                           #--- PUSHB_1   11        ;PUSH Bytes
#SHP[rp2]        11         ;SHift Point using reference point
#                           #--- PUSHB_2   10 10     ;PUSH Bytes
#MIRP[min,black] estemw 10  ;Move Indirect Relative Point
#                           #--- PUSHB_1   5         ;PUSH Bytes
#SHP[rp2]        5          ;SHift Point using reference point
#                           #--- PUSHB_3   10 0 10   ;PUSH Bytes
#CALL            10 0 10    ;CALL function
#                           #--- PUSHB_4   64 10 8 9 ;PUSH Bytes
#CALL            9 8 10 64  ;CALL function
#                           #--- PUSHB_3   0 10 10   ;PUSH Bytes
#CALL            10 10 0    ;CALL function
#                           #--- PUSHB_4   64 0 2 9  ;PUSH Bytes
#CALL            9 2 0 64   ;CALL function
#                           #--- PUSHB_2   15 1      ;PUSH Bytes
#CALL            1 15       ;CALL function
#                           #--- PUSHB_2   10 0      ;PUSH Bytes
#SRP1            0          ;Set Reference Point 1
#SRP2            10         ;Set Reference Point 2
#                           #--- PUSHB_1   4         ;PUSH Bytes
#IP              4          ;Interpolate Point
u_x1(14, (0,11),'estemw',(10,6), 15)
srp1    14
srp2    10
ip  2
ip  13
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   13 2      ;PUSH Bytes
SRP1            2          ;Set Reference Point 1
SRP2            13         ;Set Reference Point 2
                           #--- PUSHB_1   3         ;PUSH Bytes
IP              3          ;Interpolate Point
                           #--- PUSHB_1   4         ;PUSH Bytes
SRP1            4          ;Set Reference Point 1
                           #--- PUSHB_1   12        ;PUSH Bytes
IP              12         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'fraction': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   2 1 0     ;PUSH Bytes
CALL            0 1 2      ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   4         ;PUSH Bytes
MDAP[rnd]       4          ;Move Direct Absolute Point
                           #--- PUSHB_2   5 1       ;PUSH Bytes
CALL            1 5        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'g': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   3 1 0     ;PUSH Bytes
CALL            0 1 3      ;CALL function
                           #--- PUSHB_2   39 6      ;PUSH Bytes
MIRP[min,black] estemtc 39 ;Move Indirect Relative Point
                           #--- PUSHB_3   18 0 0    ;PUSH Bytes
CALL            0 0 18     ;CALL function
                           #--- PUSHB_2   26 6      ;PUSH Bytes
MIRP[min,black] estemtc 26 ;Move Indirect Relative Point
                           #--- PUSHB_3   26 18 10  ;PUSH Bytes
CALL            10 18 26   ;CALL function
                           #--- PUSHB_4   64 26 22 9 ;PUSH Bytes
CALL            9 22 26 64 ;CALL function
                           #--- PUSHB_3   13 3 0    ;PUSH Bytes
CALL            0 3 13     ;CALL function
                           #--- PUSHB_3   9 3 0     ;PUSH Bytes
CALL            0 3 9      ;CALL function
                           #--- PUSHB_2   33 6      ;PUSH Bytes
MIRP[min,black] estemtc 33 ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   42        ;PUSH Bytes
#MDAP[rnd]       42         ;Move Direct Absolute Point
#                           #--- PUSHB_1   6         ;PUSH Bytes
#MDRP[rp0,rnd,white] 6          ;Move Direct Relative Point
#                           #--- PUSHB_2   36 12     ;PUSH Bytes
#MIRP[min,black] ecstemw 36 ;Move Indirect Relative Point
#                           #--- PUSHB_1   23        ;PUSH Bytes
#SHP[rp2]        23         ;SHift Point using reference point
#                           #--- PUSHB_1   36        ;PUSH Bytes
#SRP0            36         ;Set Reference Point 0
#                           #--- PUSHB_2   21 10     ;PUSH Bytes
#MIRP[min,black] estemw 21  ;Move Indirect Relative Point
#                           #--- PUSHB_1   21        ;PUSH Bytes
#MDAP[rnd]       21         ;Move Direct Absolute Point
#                           #--- PUSHB_1   36        ;PUSH Bytes
#SRP0            36         ;Set Reference Point 0
#                           #--- PUSHB_2   30 1      ;PUSH Bytes
#CALL            1 30       ;CALL function
#                           #--- PUSHB_2   0 12      ;PUSH Bytes
#SHP[rp2]        12         ;SHift Point using reference point
#SHP[rp2]        0          ;SHift Point using reference point
#                           #--- PUSHB_2   15 10     ;PUSH Bytes
#MIRP[min,black] estemw 15  ;Move Indirect Relative Point
#                           #--- PUSHB_2   43 1      ;PUSH Bytes
#CALL            1 43       ;CALL function
#                           #--- PUSHB_2   30 36     ;PUSH Bytes
#SRP1            36         ;Set Reference Point 1
#SRP2            30         ;Set Reference Point 2
#                           #--- PUSHB_3   3 9 18    ;PUSH Bytes
#IP              18         ;Interpolate Point
#IP              9          ;Interpolate Point
#IP              3          ;Interpolate Point
u_x2(42,6,'estemwc',36, (0,30,12),'estemw',15, 43)
srp0    6
mdrp[rp0,rnd,grey]  22
mirp[min,black] estemtc 23
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   39 3      ;PUSH Bytes
SRP1            3          ;Set Reference Point 1
SRP2            39         ;Set Reference Point 2
                           #--- PUSHB_1   0         ;PUSH Bytes
IP              0          ;Interpolate Point
                           #--- PUSHB_1   33        ;PUSH Bytes
SRP1            33         ;Set Reference Point 1
                           #--- PUSHB_1   6         ;PUSH Bytes
IP              6          ;Interpolate Point
                           #--- PUSHB_1   13        ;PUSH Bytes
SRP2            13         ;Set Reference Point 2
                           #--- PUSHB_1   12        ;PUSH Bytes
IP              12         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'grave': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   3 5 0     ;PUSH Bytes
CALL            0 5 3      ;CALL function
                           #--- PUSHB_5   1 6 0 22 4 ;PUSH Bytes
CALL            4 22 0 6 1 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   4         ;PUSH Bytes
MDAP[rnd]       4          ;Move Direct Absolute Point
                           #--- PUSHB_1   2         ;PUSH Bytes
MDRP[rp0,rnd,white] 2          ;Move Direct Relative Point
                           #--- PUSHB_5   0 12 0 10 4 ;PUSH Bytes
CALL            4 10 0 12 0 ;CALL function
                           #--- PUSHB_2   5 1       ;PUSH Bytes
CALL            1 5        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'greater': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   25 1 0    ;PUSH Bytes
CALL            0 1 25     ;CALL function
                           #--- PUSHB_2   26 6      ;PUSH Bytes
MIRP[min,black] estemtc 26 ;Move Indirect Relative Point
                           #--- PUSHB_3   16 5 0    ;PUSH Bytes
CALL            0 5 16     ;CALL function
                           #--- PUSHB_2   9 6       ;PUSH Bytes
MIRP[min,black] estemtc 9  ;Move Indirect Relative Point
                           #--- PUSHB_3   9 16 10   ;PUSH Bytes
CALL            10 16 9    ;CALL function
                           #--- PUSHB_4   64 9 13 9 ;PUSH Bytes
CALL            9 13 9 64  ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   28        ;PUSH Bytes
MDAP[rnd]       28         ;Move Direct Absolute Point
                           #--- PUSHB_1   13        ;PUSH Bytes
MDRP[rp0,rnd,white] 13         ;Move Direct Relative Point
                           #--- PUSHB_2   12 10     ;PUSH Bytes
MIRP[min,black] estemw 12  ;Move Indirect Relative Point
                           #--- PUSHB_1   12        ;PUSH Bytes
SRP0            12         ;Set Reference Point 0
                           #--- PUSHB_2   25 1      ;PUSH Bytes
CALL            1 25       ;CALL function
                           #--- PUSHB_1   1         ;PUSH Bytes
SHP[rp2]        1          ;SHift Point using reference point
                           #--- PUSHB_2   24 12     ;PUSH Bytes
MIRP[min,black] ecstemw 24 ;Move Indirect Relative Point
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_1   24        ;PUSH Bytes
SRP0            24         ;Set Reference Point 0
                           #--- PUSHB_2   6 1       ;PUSH Bytes
CALL            1 6        ;CALL function
                           #--- PUSHB_2   19 10     ;PUSH Bytes
MIRP[min,black] estemw 19  ;Move Indirect Relative Point
                           #--- PUSHB_2   29 1      ;PUSH Bytes
CALL            1 29       ;CALL function
                           #--- PUSHB_2   12 13     ;PUSH Bytes
SRP1            13         ;Set Reference Point 1
SRP2            12         ;Set Reference Point 2
                           #--- PUSHB_1   14        ;PUSH Bytes
IP              14         ;Interpolate Point
                           #--- PUSHB_2   0 25      ;PUSH Bytes
SRP1            25         ;Set Reference Point 1
SRP2            0          ;Set Reference Point 2
                           #--- PUSHB_3   4 9 16    ;PUSH Bytes
IP              16         ;Interpolate Point
IP              9          ;Interpolate Point
IP              4          ;Interpolate Point
                           #--- PUSHB_2   19 6      ;PUSH Bytes
SRP1            6          ;Set Reference Point 1
SRP2            19         ;Set Reference Point 2
                           #--- PUSHB_1   22        ;PUSH Bytes
IP              22         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   9 26      ;PUSH Bytes
SRP1            26         ;Set Reference Point 1
SRP2            9          ;Set Reference Point 2
                           #--- PUSHB_2   0 21      ;PUSH Bytes
IP              21         ;Interpolate Point
IP              0          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'guillemotleft': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   10 4 0    ;PUSH Bytes
CALL            0 4 10     ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   14        ;PUSH Bytes
MDAP[rnd]       14         ;Move Direct Absolute Point
                           #--- PUSHB_2   15 1      ;PUSH Bytes
CALL            1 15       ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'guilsinglleft': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   7         ;PUSH Bytes
MDAP[rnd]       7          ;Move Direct Absolute Point
                           #--- PUSHB_1   1         ;PUSH Bytes
MDRP[rp0,rnd,white] 1          ;Move Direct Relative Point
                           #--- PUSHB_5   6 12 0 8 4 ;PUSH Bytes
CALL            4 8 0 12 6 ;CALL function
                           #--- PUSHB_1   4         ;PUSH Bytes
SHP[rp2]        4          ;SHift Point using reference point
                           #--- PUSHB_2   8 1       ;PUSH Bytes
CALL            1 8        ;CALL function
                           #--- PUSHB_2   6 1       ;PUSH Bytes
SRP1            1          ;Set Reference Point 1
SRP2            6          ;Set Reference Point 2
                           #--- PUSHB_3   0 3 5     ;PUSH Bytes
IP              5          ;Interpolate Point
IP              3          ;Interpolate Point
IP              0          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'guilsinglright': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   7         ;PUSH Bytes
MDAP[rnd]       7          ;Move Direct Absolute Point
                           #--- PUSHB_1   1         ;PUSH Bytes
MDRP[rp0,rnd,white] 1          ;Move Direct Relative Point
                           #--- PUSHB_1   4         ;PUSH Bytes
SHP[rp2]        4          ;SHift Point using reference point
                           #--- PUSHB_5   0 12 0 8 4 ;PUSH Bytes
CALL            4 8 0 12 0 ;CALL function
                           #--- PUSHB_2   8 1       ;PUSH Bytes
CALL            1 8        ;CALL function
                           #--- PUSHB_2   0 1       ;PUSH Bytes
SRP1            1          ;Set Reference Point 1
SRP2            0          ;Set Reference Point 2
                           #--- PUSHB_1   3         ;PUSH Bytes
IP              3          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'h': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_1   10        ;PUSH Bytes
SHP[rp1]        10         ;SHift Point using reference point
                           #--- PUSHB_3   1 5 0     ;PUSH Bytes
CALL            0 5 1      ;CALL function
                           #--- PUSHB_3   6 3 0     ;PUSH Bytes
CALL            0 3 6      ;CALL function
                           #--- PUSHB_2   15 6      ;PUSH Bytes
MIRP[min,black] estemtc 15 ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   20        ;PUSH Bytes
#MDAP[rnd]       20         ;Move Direct Absolute Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#MDRP[rp0,rnd,white] 0          ;Move Direct Relative Point
#                           #--- PUSHB_2   19 10     ;PUSH Bytes
#MIRP[min,black] estemw 19  ;Move Indirect Relative Point
#                           #--- PUSHB_1   2         ;PUSH Bytes
#SHP[rp2]        2          ;SHift Point using reference point
#                           #--- PUSHB_1   19        ;PUSH Bytes
#SRP0            19         ;Set Reference Point 0
#                           #--- PUSHB_2   11 1      ;PUSH Bytes
#CALL            1 11       ;CALL function
#                           #--- PUSHB_2   10 10     ;PUSH Bytes
#MIRP[min,black] estemw 10  ;Move Indirect Relative Point
#                           #--- PUSHB_2   21 1      ;PUSH Bytes
#CALL            1 21       ;CALL function
#                           #--- PUSHB_2   11 19     ;PUSH Bytes
#SRP1            19         ;Set Reference Point 1
#SRP2            11         ;Set Reference Point 2
#                           #--- PUSHB_1   6         ;PUSH Bytes
#IP              6          ;Interpolate Point
u_x2(20,0,'estemw',(3,18), 12,'estemw',9,21)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   6 15      ;PUSH Bytes
SRP1            15         ;Set Reference Point 1
SRP2            6          ;Set Reference Point 2
                           #--- PUSHB_1   3         ;PUSH Bytes
IP              3          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'hyphen': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   1         ;PUSH Bytes
MDAP[rnd]       1          ;Move Direct Absolute Point
                           #--- PUSHB_5   2 6 0 31 4 ;PUSH Bytes
CALL            4 31 0 6 2 ;CALL function
                           #--- PUSHB_5   2 6 0 31 4 ;PUSH Bytes
CALL            4 31 0 6 2 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   4         ;PUSH Bytes
MDAP[rnd]       4          ;Move Direct Absolute Point
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_5   0 12 0 8 4 ;PUSH Bytes
CALL            4 8 0 12 0 ;CALL function
                           #--- PUSHB_2   5 1       ;PUSH Bytes
CALL            1 5        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'i': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   4 1 0     ;PUSH Bytes
CALL            0 1 4      ;CALL function
                           #--- PUSHB_3   1 5 0     ;PUSH Bytes
CALL            0 5 1      ;CALL function
                           #--- PUSHB_5   0 6 0 42 4 ;PUSH Bytes
CALL            4 42 0 6 0 ;CALL function
                           #--- PUSHB_3   5 3 0     ;PUSH Bytes
CALL            0 3 5      ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   8         ;PUSH Bytes
#MDAP[rnd]       8          ;Move Direct Absolute Point
#                           #--- PUSHB_1   4         ;PUSH Bytes
#MDRP[rp0,rnd,white] 4          ;Move Direct Relative Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#SHP[rp2]        0          ;SHift Point using reference point
#                           #--- PUSHB_2   7 10      ;PUSH Bytes
#MIRP[min,black] estemw 7   ;Move Indirect Relative Point
#                           #--- PUSHB_1   2         ;PUSH Bytes
#SHP[rp2]        2          ;SHift Point using reference point
#                           #--- PUSHB_2   7 10      ;PUSH Bytes
#MIRP[min,black] estemw 7   ;Move Indirect Relative Point
#                           #--- PUSHB_2   9 1       ;PUSH Bytes
#CALL            1 9        ;CALL function
u_x1(8,(4,0),'estemw',(7,3),9)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'j': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   16 0 0    ;PUSH Bytes
CALL            0 0 16     ;CALL function
                           #--- PUSHB_2   7 6       ;PUSH Bytes
MIRP[min,black] estemtc 7  ;Move Indirect Relative Point
                           #--- PUSHB_3   1 5 0     ;PUSH Bytes
CALL            0 5 1      ;CALL function
                           #--- PUSHB_5   0 6 0 42 4 ;PUSH Bytes
CALL            4 42 0 6 0 ;CALL function
                           #--- PUSHB_3   11 3 0    ;PUSH Bytes
CALL            0 3 11     ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   18        ;PUSH Bytes
#MDAP[rnd]       18         ;Move Direct Absolute Point
#                           #--- PUSHB_1   10        ;PUSH Bytes
#MDRP[rp0,rnd,white] 10         ;Move Direct Relative Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#SHP[rp2]        0          ;SHift Point using reference point
#                           #--- PUSHB_2   13 10     ;PUSH Bytes
#MIRP[min,black] estemw 13  ;Move Indirect Relative Point
#                           #--- PUSHB_1   2         ;PUSH Bytes
#SHP[rp2]        2          ;SHift Point using reference point
#                           #--- PUSHB_2   19 1      ;PUSH Bytes
#CALL            1 19       ;CALL function
u_x1(18,(10,0),'estemw',(13,3),19)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   7 16      ;PUSH Bytes
SRP1            16         ;Set Reference Point 1
SRP2            7          ;Set Reference Point 2
                           #--- PUSHB_1   4         ;PUSH Bytes
IP              4          ;Interpolate Point
                           #--- PUSHB_1   11        ;PUSH Bytes
SRP1            11         ;Set Reference Point 1
                           #--- PUSHB_1   5         ;PUSH Bytes
IP              5          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'k': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_1   7         ;PUSH Bytes
SHP[rp1]        7          ;SHift Point using reference point
                           #--- PUSHB_3   1 5 0     ;PUSH Bytes
CALL            0 5 1      ;CALL function
                           #--- PUSHB_3   4 3 0     ;PUSH Bytes
CALL            0 3 4      ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   12        ;PUSH Bytes
#MDAP[rnd]       12         ;Move Direct Absolute Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#MDRP[rp0,rnd,white] 0          ;Move Direct Relative Point
#                           #--- PUSHB_2   11 10     ;PUSH Bytes
#MIRP[min,black] estemw 11  ;Move Indirect Relative Point
#                           #--- PUSHB_1   2         ;PUSH Bytes
#SHP[rp2]        2          ;SHift Point using reference point
#                           #--- PUSHB_2   13 1      ;PUSH Bytes
#CALL            1 13       ;CALL function
u_x2(12,0,'estemw',(11,3), 8,'estemwc',7,13)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   4 0       ;PUSH Bytes
SRP1            0          ;Set Reference Point 1
SRP2            4          ;Set Reference Point 2
                           #--- PUSHB_2   3 9       ;PUSH Bytes
IP              9          ;Interpolate Point
IP              3          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'l': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_3   1 5 0     ;PUSH Bytes
CALL            0 5 1      ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   4         ;PUSH Bytes
#MDAP[rnd]       4          ;Move Direct Absolute Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#MDRP[rp0,rnd,white] 0          ;Move Direct Relative Point
#                           #--- PUSHB_2   3 10      ;PUSH Bytes
#MIRP[min,black] estemw 3   ;Move Indirect Relative Point
#                           #--- PUSHB_2   3 10      ;PUSH Bytes
#MIRP[min,black] estemw 3   ;Move Indirect Relative Point
#                           #--- PUSHB_2   5 1       ;PUSH Bytes
#CALL            1 5        ;CALL function
u_x1(4,0,'estemw',3,5)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'less': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   5         ;PUSH Bytes
MDAP[rnd]       5          ;Move Direct Absolute Point
                           #--- PUSHB_2   6 6       ;PUSH Bytes
MIRP[min,black] estemtc 6  ;Move Indirect Relative Point
                           #--- PUSHB_1   1         ;PUSH Bytes
MDAP[rnd]       1          ;Move Direct Absolute Point
                           #--- PUSHB_2   2 6       ;PUSH Bytes
MIRP[min,black] estemtc 2  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   8         ;PUSH Bytes
MDAP[rnd]       8          ;Move Direct Absolute Point
                           #--- PUSHB_2   9 1       ;PUSH Bytes
CALL            1 9        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'logicalnot': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   3         ;PUSH Bytes
MDAP[rnd]       3          ;Move Direct Absolute Point
                           #--- PUSHB_5   4 8 0 64 4 ;PUSH Bytes
CALL            4 64 0 8 4 ;CALL function
                           #--- PUSHB_3   3 4 10    ;PUSH Bytes
CALL            10 4 3     ;CALL function
                           #--- PUSHB_4   64 3 1 9  ;PUSH Bytes
CALL            9 1 3 64   ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   6         ;PUSH Bytes
MDAP[rnd]       6          ;Move Direct Absolute Point
                           #--- PUSHB_1   1         ;PUSH Bytes
MDRP[rp0,rnd,white] 1          ;Move Direct Relative Point
                           #--- PUSHB_5   0 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 0 ;CALL function
                           #--- PUSHB_3   1 0 10    ;PUSH Bytes
CALL            10 0 1     ;CALL function
                           #--- PUSHB_4   64 1 3 9  ;PUSH Bytes
CALL            9 3 1 64   ;CALL function
                           #--- PUSHB_2   7 1       ;PUSH Bytes
CALL            1 7        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'm': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   12 1 0    ;PUSH Bytes
CALL            0 1 12     ;CALL function
                           #--- PUSHB_2   2 28      ;PUSH Bytes
SHP[rp1]        28         ;SHift Point using reference point
SHP[rp1]        2          ;SHift Point using reference point
                           #--- PUSHB_3   13 3 0    ;PUSH Bytes
CALL            0 3 13     ;CALL function
                           #--- PUSHB_3   18 3 0    ;PUSH Bytes
CALL            0 3 18     ;CALL function
                           #--- PUSHB_1   24        ;PUSH Bytes
SHP[rp1]        24         ;SHift Point using reference point
                           #--- PUSHB_2   7 6       ;PUSH Bytes
MIRP[min,black] estemtc 7  ;Move Indirect Relative Point
                           #--- PUSHB_1   33        ;PUSH Bytes
SHP[rp2]        33         ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   36        ;PUSH Bytes
#MDAP[rnd]       36         ;Move Direct Absolute Point
#                           #--- PUSHB_1   12        ;PUSH Bytes
#MDRP[rp0,rnd,white] 12         ;Move Direct Relative Point
#                           #--- PUSHB_2   11 10     ;PUSH Bytes
#MIRP[min,black] estemw 11  ;Move Indirect Relative Point
#                           #--- PUSHB_1   14        ;PUSH Bytes
#SHP[rp2]        14         ;SHift Point using reference point
#                           #--- PUSHB_1   11        ;PUSH Bytes
#SRP0            11         ;Set Reference Point 0
#                           #--- PUSHB_2   3 1       ;PUSH Bytes
#CALL            1 3        ;CALL function
#                           #--- PUSHB_2   2 10      ;PUSH Bytes
#MIRP[min,black] estemw 2   ;Move Indirect Relative Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#SHP[rp2]        0          ;SHift Point using reference point
#                           #--- PUSHB_1   2         ;PUSH Bytes
#SRP0            2          ;Set Reference Point 0
#                           #--- PUSHB_2   29 1      ;PUSH Bytes
#CALL            1 29       ;CALL function
#                           #--- PUSHB_2   28 10     ;PUSH Bytes
#MIRP[min,black] estemw 28  ;Move Indirect Relative Point
#                           #--- PUSHB_2   37 1      ;PUSH Bytes
#CALL            1 37       ;CALL function
#                           #--- PUSHB_2   3 11      ;PUSH Bytes
#SRP1            11         ;Set Reference Point 1
#SRP2            3          ;Set Reference Point 2
#                           #--- PUSHB_1   18        ;PUSH Bytes
#IP              18         ;Interpolate Point
#                           #--- PUSHB_1   2         ;PUSH Bytes
#SRP1            2          ;Set Reference Point 1
#                           #--- PUSHB_1   21        ;PUSH Bytes
#IP              21         ;Interpolate Point
#                           #--- PUSHB_1   29        ;PUSH Bytes
#SRP2            29         ;Set Reference Point 2
#                           #--- PUSHB_1   24        ;PUSH Bytes
#IP              24         ;Interpolate Point
u_x3(36,12,'estemw',(11,15), 3,'estemw',2, 29,'estemw',28,37)
srp1    3
srp2    2
ip  21
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   13 7      ;PUSH Bytes
SRP1            7          ;Set Reference Point 1
SRP2            13         ;Set Reference Point 2
                           #--- PUSHB_2   15 21     ;PUSH Bytes
IP              21         ;Interpolate Point
IP              15         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'macron': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   1         ;PUSH Bytes
MDAP[rnd]       1          ;Move Direct Absolute Point
                           #--- PUSHB_2   2 7       ;PUSH Bytes
MIRP[min,black] cvt_7 2    ;Move Indirect Relative Point
                           #--- PUSHB_2   2 7       ;PUSH Bytes
MIRP[min,black] cvt_7 2    ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   4         ;PUSH Bytes
MDAP[rnd]       4          ;Move Direct Absolute Point
                           #--- PUSHB_2   5 1       ;PUSH Bytes
CALL            1 5        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'minute': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   2         ;PUSH Bytes
MDAP[rnd]       2          ;Move Direct Absolute Point
                           #--- PUSHB_5   3 6 0 7 4 ;PUSH Bytes
CALL            4 7 0 6 3  ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   4         ;PUSH Bytes
MDAP[rnd]       4          ;Move Direct Absolute Point
                           #--- PUSHB_1   2         ;PUSH Bytes
MDRP[rp0,rnd,white] 2          ;Move Direct Relative Point
                           #--- PUSHB_5   0 12 0 10 4 ;PUSH Bytes
CALL            4 10 0 12 0 ;CALL function
                           #--- PUSHB_2   5 1       ;PUSH Bytes
CALL            1 5        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   3 2       ;PUSH Bytes
SRP1            2          ;Set Reference Point 1
SRP2            3          ;Set Reference Point 2
                           #--- PUSHB_1   0         ;PUSH Bytes
IP              0          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'mu': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_3   6 1 0     ;PUSH Bytes
CALL            0 1 6      ;CALL function
                           #--- PUSHB_5   17 9 0 33 4 ;PUSH Bytes
CALL            4 33 0 9 17 ;CALL function
                           #--- PUSHB_3   6 17 10   ;PUSH Bytes
CALL            10 17 6    ;CALL function
                           #--- PUSHB_4   64 6 11 9 ;PUSH Bytes
CALL            9 11 6 64  ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   23        ;PUSH Bytes
MDAP[rnd]       23         ;Move Direct Absolute Point
                           #--- PUSHB_1   11        ;PUSH Bytes
MDRP[rp0,rnd,white] 11         ;Move Direct Relative Point
                           #--- PUSHB_5   10 10 0 30 4 ;PUSH Bytes
CALL            4 30 0 10 10 ;CALL function
                           #--- PUSHB_1   13        ;PUSH Bytes
SHP[rp2]        13         ;SHift Point using reference point
                           #--- PUSHB_1   10        ;PUSH Bytes
SRP0            10         ;Set Reference Point 0
                           #--- PUSHB_2   20 1      ;PUSH Bytes
CALL            1 20       ;CALL function
                           #--- PUSHB_5   0 10 0 30 4 ;PUSH Bytes
CALL            4 30 0 10 0 ;CALL function
                           #--- PUSHB_1   0         ;PUSH Bytes
SRP0            0          ;Set Reference Point 0
                           #--- PUSHB_5   1 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 1 ;CALL function
                           #--- PUSHB_1   1         ;PUSH Bytes
MDAP[rnd]       1          ;Move Direct Absolute Point
                           #--- PUSHB_2   24 1      ;PUSH Bytes
CALL            1 24       ;CALL function
                           #--- PUSHB_2   20 10     ;PUSH Bytes
SRP1            10         ;Set Reference Point 1
SRP2            20         ;Set Reference Point 2
                           #--- PUSHB_1   6         ;PUSH Bytes
IP              6          ;Interpolate Point
                           #--- PUSHB_1   1         ;PUSH Bytes
SRP1            1          ;Set Reference Point 1
                           #--- PUSHB_1   3         ;PUSH Bytes
IP              3          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   17 1      ;PUSH Bytes
SRP1            1          ;Set Reference Point 1
SRP2            17         ;Set Reference Point 2
                           #--- PUSHB_3   2 3 9     ;PUSH Bytes
IP              9          ;Interpolate Point
IP              3          ;Interpolate Point
IP              2          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'n': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_1   10        ;PUSH Bytes
SHP[rp1]        10         ;SHift Point using reference point
                           #--- PUSHB_3   1 3 0     ;PUSH Bytes
CALL            0 3 1      ;CALL function
                           #--- PUSHB_3   6 3 0     ;PUSH Bytes
CALL            0 3 6      ;CALL function
                           #--- PUSHB_2   15 6      ;PUSH Bytes
MIRP[min,black] estemtc 15 ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   20        ;PUSH Bytes
#MDAP[rnd]       20         ;Move Direct Absolute Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#MDRP[rp0,rnd,white] 0          ;Move Direct Relative Point
#                           #--- PUSHB_2   19 10     ;PUSH Bytes
#MIRP[min,black] estemw 19  ;Move Indirect Relative Point
#                           #--- PUSHB_1   2         ;PUSH Bytes
#SHP[rp2]        2          ;SHift Point using reference point
#                           #--- PUSHB_1   19        ;PUSH Bytes
#SRP0            19         ;Set Reference Point 0
#                           #--- PUSHB_2   11 1      ;PUSH Bytes
#CALL            1 11       ;CALL function
#                           #--- PUSHB_2   10 10     ;PUSH Bytes
#MIRP[min,black] estemw 10  ;Move Indirect Relative Point
#                           #--- PUSHB_2   21 1      ;PUSH Bytes
#CALL            1 21       ;CALL function
#                           #--- PUSHB_2   11 19     ;PUSH Bytes
#SRP1            19         ;Set Reference Point 1
#SRP2            11         ;Set Reference Point 2
#                           #--- PUSHB_1   6         ;PUSH Bytes
#IP              6          ;Interpolate Point
u_x2(20,0,'estemw',(19,3), 11,'estemw',10, 21)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   1 15      ;PUSH Bytes
SRP1            15         ;Set Reference Point 1
SRP2            1          ;Set Reference Point 2
                           #--- PUSHB_1   3         ;PUSH Bytes
IP              3          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'nine': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_2   7 6       ;PUSH Bytes
MIRP[min,black] estemtc 7  ;Move Indirect Relative Point
                           #--- PUSHB_3   7 0 10    ;PUSH Bytes
CALL            10 0 7     ;CALL function
                           #--- PUSHB_4   64 7 3 9  ;PUSH Bytes
CALL            9 3 7 64   ;CALL function
                           #--- PUSHB_3   19 5 0    ;PUSH Bytes
CALL            0 5 19     ;CALL function
                           #--- PUSHB_2   31 6      ;PUSH Bytes
MIRP[min,black] estemtc 31 ;Move Indirect Relative Point
                           #--- PUSHB_5   13 25 0 19 13 ;PUSH Bytes
CALL            13 19 0 25 13 ;CALL function
                           #--- PUSHB_2   13 6      ;PUSH Bytes
MIRP[min,black] estemtc 13 ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   37        ;PUSH Bytes
#MDAP[rnd]       37         ;Move Direct Absolute Point
#                           #--- PUSHB_1   16        ;PUSH Bytes
#MDRP[rp0,rnd,white] 16         ;Move Direct Relative Point
#                           #--- PUSHB_2   34 10     ;PUSH Bytes
#MIRP[min,black] estemw 34  ;Move Indirect Relative Point
#                           #--- PUSHB_1   4         ;PUSH Bytes
#SHP[rp2]        4          ;SHift Point using reference point
#                           #--- PUSHB_1   34        ;PUSH Bytes
#SRP0            34         ;Set Reference Point 0
#                           #--- PUSHB_5   3 10 0 47 4 ;PUSH Bytes
#CALL            4 47 0 10 3 ;CALL function
#                           #--- PUSHB_1   3         ;PUSH Bytes
#MDAP[rnd]       3          ;Move Direct Absolute Point
#                           #--- PUSHB_1   34        ;PUSH Bytes
#SRP0            34         ;Set Reference Point 0
#                           #--- PUSHB_2   28 1      ;PUSH Bytes
#CALL            1 28       ;CALL function
#                           #--- PUSHB_5   22 12 0 37 4 ;PUSH Bytes
#CALL            4 37 0 12 22 ;CALL function
#                           #--- PUSHB_1   22        ;PUSH Bytes
#SRP0            22         ;Set Reference Point 0
#                           #--- PUSHB_2   10 12     ;PUSH Bytes
#MIRP[min,black] ecstemw 10 ;Move Indirect Relative Point
#                           #--- PUSHB_1   10        ;PUSH Bytes
#MDAP[rnd]       10         ;Move Direct Absolute Point
#                           #--- PUSHB_2   38 1      ;PUSH Bytes
#CALL            1 38       ;CALL function
#                           #--- PUSHB_2   28 34     ;PUSH Bytes
#SRP1            34         ;Set Reference Point 1
#SRP2            28         ;Set Reference Point 2
#                           #--- PUSHB_4   0 7 13 19 ;PUSH Bytes
#                           #--- DEPTH     #4        ;DEPTH of the stack
#SLOOP           4          ;Set LOOP variable
#IP              19 13 7 0  ;Interpolate Point
#                           #--- PUSHB_1   10        ;PUSH Bytes
#SRP1            10         ;Set Reference Point 1
#                           #--- PUSHB_1   9         ;PUSH Bytes
#IP              9          ;Interpolate Point
u_x2(37, 16,'estemw',34, 10,'estemw',22, 38)
srp0    16
mdrp[rp0,rnd,grey]  3
mirp[min,black] estemw  4
srp0    10
mdrp[grey]  28
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   25 13     ;PUSH Bytes
SRP1            13         ;Set Reference Point 1
SRP2            25         ;Set Reference Point 2
                           #--- PUSHB_1   10        ;PUSH Bytes
IP              10         ;Interpolate Point
                           #--- PUSHB_1   31        ;PUSH Bytes
SRP1            31         ;Set Reference Point 1
                           #--- PUSHB_2   22 16     ;PUSH Bytes
IP              16         ;Interpolate Point
IP              22         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'numbersign': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   5 1 0     ;PUSH Bytes
CALL            0 1 5      ;CALL function
                           #--- PUSHB_3   0 1 4     ;PUSH Bytes
SHP[rp1]        4          ;SHift Point using reference point
SHP[rp1]        1          ;SHift Point using reference point
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_3   14 5 0    ;PUSH Bytes
CALL            0 5 14     ;CALL function
                           #--- PUSHB_3   15 18 19  ;PUSH Bytes
SHP[rp1]        19         ;SHift Point using reference point
SHP[rp1]        18         ;SHift Point using reference point
SHP[rp1]        15         ;SHift Point using reference point
                           #--- PUSHB_5   7 8 5 14 13 ;PUSH Bytes
CALL            13 14 5 8 7 ;CALL function
                           #--- PUSHB_4   9 24 28 31 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
SHP[rp1]        31 28 24 9 ;SHift Point using reference point
                           #--- PUSHB_2   7 6       ;PUSH Bytes
MIRP[min,black] estemtc 7  ;Move Indirect Relative Point
                           #--- PUSHB_4   2 3 6 27  ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
SHP[rp2]        27 6 3 2   ;SHift Point using reference point
                           #--- PUSHB_5   12 11 5 14 13 ;PUSH Bytes
CALL            13 14 5 11 12 ;CALL function
                           #--- PUSHB_4   10 23 29 30 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
SHP[rp1]        30 29 23 10 ;SHift Point using reference point
                           #--- PUSHB_2   12 6      ;PUSH Bytes
MIRP[min,black] estemtc 12 ;Move Indirect Relative Point
                           #--- PUSHB_3   13 16 20  ;PUSH Bytes
SHP[rp2]        20         ;SHift Point using reference point
SHP[rp2]        16         ;SHift Point using reference point
SHP[rp2]        13         ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   32        ;PUSH Bytes
MDAP[rnd]       32         ;Move Direct Absolute Point
                           #--- PUSHB_2   33 1      ;PUSH Bytes
CALL            1 33       ;CALL function
                           #--- PUSHB_1   54        ;PUSH Bytes
SMD             54         ;Set Minimum Distance
                           #--- PUSHB_2   5 10      ;PUSH Bytes
SDPVTL[orthog]  10 5       ;Set Dual Projection Vector To Line
                           #--- PUSHB_1   5         ;PUSH Bytes
MDAP[no-rnd]    5          ;Move Direct Absolute Point
                           #--- PUSHB_1   30        ;PUSH Bytes
MDAP[no-rnd]    30         ;Move Direct Absolute Point
                           #--- PUSHB_1   5         ;PUSH Bytes
SRP0            5          ;Set Reference Point 0
                           #--- PUSHB_2   4 13      ;PUSH Bytes
MIRP[rp0,min,black] cvt_13 4   ;Move Indirect Relative Point
                           #--- PUSHB_1   30        ;PUSH Bytes
SRP0            30         ;Set Reference Point 0
                           #--- PUSHB_2   10 13     ;PUSH Bytes
MIRP[rp0,min,black] cvt_13 10  ;Move Indirect Relative Point
                           #--- PUSHB_2   13 14     ;PUSH Bytes
SDPVTL[orthog]  14 13      ;Set Dual Projection Vector To Line
                           #--- PUSHB_1   13        ;PUSH Bytes
MDAP[no-rnd]    13         ;Move Direct Absolute Point
                           #--- PUSHB_1   15        ;PUSH Bytes
MDAP[no-rnd]    15         ;Move Direct Absolute Point
                           #--- PUSHB_1   13        ;PUSH Bytes
SRP0            13         ;Set Reference Point 0
                           #--- PUSHB_2   16 13     ;PUSH Bytes
MIRP[rp0,min,black] cvt_13 16  ;Move Indirect Relative Point
                           #--- PUSHB_1   15        ;PUSH Bytes
SRP0            15         ;Set Reference Point 0
                           #--- PUSHB_2   14 13     ;PUSH Bytes
MIRP[rp0,min,black] cvt_13 14  ;Move Indirect Relative Point
                           #--- PUSHB_2   1 18      ;PUSH Bytes
SDPVTL[orthog]  18 1       ;Set Dual Projection Vector To Line
                           #--- PUSHB_1   1         ;PUSH Bytes
MDAP[no-rnd]    1          ;Move Direct Absolute Point
                           #--- PUSHB_1   19        ;PUSH Bytes
MDAP[no-rnd]    19         ;Move Direct Absolute Point
                           #--- PUSHB_1   1         ;PUSH Bytes
SRP0            1          ;Set Reference Point 0
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[rp0,min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_1   19        ;PUSH Bytes
SRP0            19         ;Set Reference Point 0
                           #--- PUSHB_2   18 10     ;PUSH Bytes
MIRP[rp0,min,black] estemw 18  ;Move Indirect Relative Point
                           #--- PUSHB_1   1         ;PUSH Bytes
SRP0            1          ;Set Reference Point 0
                           #--- PUSHB_4   2 1 18 19 ;PUSH Bytes
CALL            19 18 1 2  ;CALL function
                           #--- PUSHB_1   4         ;PUSH Bytes
SRP0            4          ;Set Reference Point 0
                           #--- PUSHB_4   3 4 30 19 ;PUSH Bytes
CALL            19 30 4 3  ;CALL function
                           #--- PUSHB_1   5         ;PUSH Bytes
SRP0            5          ;Set Reference Point 0
                           #--- PUSHB_4   6 5 10 19 ;PUSH Bytes
CALL            19 10 5 6  ;CALL function
                           #--- PUSHB_4   9 5 10 19 ;PUSH Bytes
CALL            19 10 5 9  ;CALL function
                           #--- PUSHB_1   0         ;PUSH Bytes
SRP0            0          ;Set Reference Point 0
                           #--- PUSHB_4   23 0 19 19 ;PUSH Bytes
CALL            19 19 0 23 ;CALL function
                           #--- PUSHB_4   24 0 19 19 ;PUSH Bytes
CALL            19 19 0 24 ;CALL function
                           #--- PUSHB_4   27 0 19 19 ;PUSH Bytes
CALL            19 19 0 27 ;CALL function
                           #--- PUSHB_1   1         ;PUSH Bytes
SRP0            1          ;Set Reference Point 0
                           #--- PUSHB_4   28 1 18 19 ;PUSH Bytes
CALL            19 18 1 28 ;CALL function
                           #--- PUSHB_4   29 1 18 19 ;PUSH Bytes
CALL            19 18 1 29 ;CALL function
                           #--- PUSHB_1   4         ;PUSH Bytes
SRP0            4          ;Set Reference Point 0
                           #--- PUSHB_4   31 4 30 19 ;PUSH Bytes
CALL            19 30 4 31 ;CALL function
SPVTCA[x-axis]             ;Set Projection Vector To Coordinate Axis
                           #--- NPUSHB    22 0 1 2 3 4 5 6 9 10 13 14 15 16 18 19 23 24 27 28 29 30 31 ;PUSH N Bytes
MDAP[no-rnd]    31         ;Move Direct Absolute Point
MDAP[no-rnd]    30         ;Move Direct Absolute Point
MDAP[no-rnd]    29         ;Move Direct Absolute Point
MDAP[no-rnd]    28         ;Move Direct Absolute Point
MDAP[no-rnd]    27         ;Move Direct Absolute Point
MDAP[no-rnd]    24         ;Move Direct Absolute Point
MDAP[no-rnd]    23         ;Move Direct Absolute Point
MDAP[no-rnd]    19         ;Move Direct Absolute Point
MDAP[no-rnd]    18         ;Move Direct Absolute Point
MDAP[no-rnd]    16         ;Move Direct Absolute Point
MDAP[no-rnd]    15         ;Move Direct Absolute Point
MDAP[no-rnd]    14         ;Move Direct Absolute Point
MDAP[no-rnd]    13         ;Move Direct Absolute Point
MDAP[no-rnd]    10         ;Move Direct Absolute Point
MDAP[no-rnd]    9          ;Move Direct Absolute Point
MDAP[no-rnd]    6          ;Move Direct Absolute Point
MDAP[no-rnd]    5          ;Move Direct Absolute Point
MDAP[no-rnd]    4          ;Move Direct Absolute Point
MDAP[no-rnd]    3          ;Move Direct Absolute Point
MDAP[no-rnd]    2          ;Move Direct Absolute Point
MDAP[no-rnd]    1          ;Move Direct Absolute Point
MDAP[no-rnd]    0          ;Move Direct Absolute Point
                           #--- PUSHB_1   64        ;PUSH Bytes
SMD             64         ;Set Minimum Distance
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'o': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   9 1 0     ;PUSH Bytes
CALL            0 1 9      ;CALL function
                           #--- PUSHB_2   15 6      ;PUSH Bytes
MIRP[min,black] estemtc 15 ;Move Indirect Relative Point
                           #--- PUSHB_3   3 3 0     ;PUSH Bytes
CALL            0 3 3      ;CALL function
                           #--- PUSHB_2   21 6      ;PUSH Bytes
MIRP[min,black] estemtc 21 ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   24        ;PUSH Bytes
#MDAP[rnd]       24         ;Move Direct Absolute Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#MDRP[rp0,rnd,white] 0          ;Move Direct Relative Point
#                           #--- PUSHB_2   12 12     ;PUSH Bytes
#MIRP[min,black] ecstemw 12 ;Move Indirect Relative Point
#                           #--- PUSHB_1   12        ;PUSH Bytes
#SRP0            12         ;Set Reference Point 0
#                           #--- PUSHB_2   18 1      ;PUSH Bytes
#CALL            1 18       ;CALL function
#                           #--- PUSHB_2   6 12      ;PUSH Bytes
#MIRP[min,black] ecstemw 6  ;Move Indirect Relative Point
#                           #--- PUSHB_2   25 1      ;PUSH Bytes
#CALL            1 25       ;CALL function
#                           #--- PUSHB_2   18 12     ;PUSH Bytes
#SRP1            12         ;Set Reference Point 1
#SRP2            18         ;Set Reference Point 2
#                           #--- PUSHB_2   9 3       ;PUSH Bytes
#IP              3          ;Interpolate Point
#IP              9          ;Interpolate Point
u_x2(24, 0,'estemwc',12, 18,'estemwc',6, 25)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   21 15     ;PUSH Bytes
SRP1            15         ;Set Reference Point 1
SRP2            21         ;Set Reference Point 2
                           #--- PUSHB_1   0         ;PUSH Bytes
IP              0          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'one': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_3   9 5 0     ;PUSH Bytes
CALL            0 5 9      ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   11        ;PUSH Bytes
#MDAP[rnd]       11         ;Move Direct Absolute Point
#                           #--- PUSHB_1   1         ;PUSH Bytes
#MDRP[rp0,rnd,white] 1          ;Move Direct Relative Point
#                           #--- PUSHB_1   9         ;PUSH Bytes
#SHP[rp2]        9          ;SHift Point using reference point
#                           #--- PUSHB_2   0 10      ;PUSH Bytes
#MIRP[min,black] estemw 0   ;Move Indirect Relative Point
#                           #--- PUSHB_3   1 0 10    ;PUSH Bytes
#CALL            10 0 1     ;CALL function
#                           #--- PUSHB_4   64 1 6 9  ;PUSH Bytes
#CALL            9 6 1 64   ;CALL function
#                           #--- PUSHB_2   12 1      ;PUSH Bytes
#CALL            1 12       ;CALL function
u_x1(11, 1,'estemw',0, 12)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'ordfeminine': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   5         ;PUSH Bytes
MDAP[rnd]       5          ;Move Direct Absolute Point
                           #--- PUSHB_5   38 8 0 66 4 ;PUSH Bytes
CALL            4 66 0 8 38 ;CALL function
                           #--- PUSHB_1   30        ;PUSH Bytes
MDAP[rnd]       30         ;Move Direct Absolute Point
                           #--- PUSHB_2   13 8      ;PUSH Bytes
MIRP[min,black] cvt_8 13   ;Move Indirect Relative Point
                           #--- PUSHB_1   17        ;PUSH Bytes
MDAP[rnd]       17         ;Move Direct Absolute Point
                           #--- PUSHB_2   25 8      ;PUSH Bytes
MIRP[min,black] cvt_8 25   ;Move Indirect Relative Point
                           #--- PUSHB_3   17 25 10  ;PUSH Bytes
CALL            10 25 17   ;CALL function
                           #--- PUSHB_4   64 17 20 9 ;PUSH Bytes
CALL            9 20 17 64 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   41        ;PUSH Bytes
MDAP[rnd]       41         ;Move Direct Absolute Point
                           #--- PUSHB_1   8         ;PUSH Bytes
MDRP[rp0,rnd,white] 8          ;Move Direct Relative Point
                           #--- PUSHB_5   35 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 35 ;CALL function
                           #--- PUSHB_1   35        ;PUSH Bytes
SRP0            35         ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_2   13 29     ;PUSH Bytes
SHP[rp2]        29         ;SHift Point using reference point
SHP[rp2]        13         ;SHift Point using reference point
                           #--- PUSHB_5   0 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 0 ;CALL function
                           #--- PUSHB_2   42 1      ;PUSH Bytes
CALL            1 42       ;CALL function
                           #--- PUSHB_2   35 8      ;PUSH Bytes
SRP1            8          ;Set Reference Point 1
SRP2            35         ;Set Reference Point 2
                           #--- PUSHB_3   20 21 22  ;PUSH Bytes
IP              22         ;Interpolate Point
IP              21         ;Interpolate Point
IP              20         ;Interpolate Point
                           #--- PUSHB_1   1         ;PUSH Bytes
SRP1            1          ;Set Reference Point 1
                           #--- PUSHB_3   5 17 25   ;PUSH Bytes
IP              25         ;Interpolate Point
IP              17         ;Interpolate Point
IP              5          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   38 5      ;PUSH Bytes
SRP1            5          ;Set Reference Point 1
SRP2            38         ;Set Reference Point 2
                           #--- PUSHB_2   0 2       ;PUSH Bytes
IP              2          ;Interpolate Point
IP              0          ;Interpolate Point
                           #--- PUSHB_1   30        ;PUSH Bytes
SRP1            30         ;Set Reference Point 1
                           #--- PUSHB_1   8         ;PUSH Bytes
IP              8          ;Interpolate Point
                           #--- PUSHB_2   25 17     ;PUSH Bytes
SRP1            17         ;Set Reference Point 1
SRP2            25         ;Set Reference Point 2
                           #--- PUSHB_1   22        ;PUSH Bytes
IP              22         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'p': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   13 1 0    ;PUSH Bytes
CALL            0 1 13     ;CALL function
                           #--- PUSHB_2   17 6      ;PUSH Bytes
MIRP[min,black] estemtc 17 ;Move Indirect Relative Point
                           #--- PUSHB_3   13 17 10  ;PUSH Bytes
CALL            10 17 13   ;CALL function
                           #--- PUSHB_4   64 13 0 9 ;PUSH Bytes
CALL            9 0 13 64  ;CALL function
                           #--- PUSHB_3   2 3 0     ;PUSH Bytes
CALL            0 3 2      ;CALL function
                           #--- PUSHB_3   7 3 0     ;PUSH Bytes
CALL            0 3 7      ;CALL function
                           #--- PUSHB_2   23 6      ;PUSH Bytes
MIRP[min,black] estemtc 23 ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   29        ;PUSH Bytes
#MDAP[rnd]       29         ;Move Direct Absolute Point
#                           #--- PUSHB_1   2         ;PUSH Bytes
#MDRP[rp0,rnd,white] 2          ;Move Direct Relative Point
#                           #--- PUSHB_2   26 10     ;PUSH Bytes
#MIRP[min,black] estemw 26  ;Move Indirect Relative Point
#                           #--- PUSHB_2   0 3       ;PUSH Bytes
#SHP[rp2]        3          ;SHift Point using reference point
#SHP[rp2]        0          ;SHift Point using reference point
#                           #--- PUSHB_1   26        ;PUSH Bytes
#SRP0            26         ;Set Reference Point 0
#                           #--- PUSHB_2   20 1      ;PUSH Bytes
#CALL            1 20       ;CALL function
#                           #--- PUSHB_2   10 12     ;PUSH Bytes
#MIRP[min,black] ecstemw 10 ;Move Indirect Relative Point
#                           #--- PUSHB_2   30 1      ;PUSH Bytes
#CALL            1 30       ;CALL function
#                           #--- PUSHB_2   20 26     ;PUSH Bytes
#SRP1            26         ;Set Reference Point 1
#SRP2            20         ;Set Reference Point 2
#                           #--- PUSHB_2   7 13      ;PUSH Bytes
#IP              13         ;Interpolate Point
#IP              7          ;Interpolate Point
u_x2(29, 1,'estemw',(0,26,4), 20,'estemwc',10, 30)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   17 13     ;PUSH Bytes
SRP1            13         ;Set Reference Point 1
SRP2            17         ;Set Reference Point 2
                           #--- PUSHB_1   16        ;PUSH Bytes
IP              16         ;Interpolate Point
                           #--- PUSHB_1   23        ;PUSH Bytes
SRP1            23         ;Set Reference Point 1
                           #--- PUSHB_2   10 26     ;PUSH Bytes
IP              26         ;Interpolate Point
IP              10         ;Interpolate Point
                           #--- PUSHB_1   2         ;PUSH Bytes
SRP2            2          ;Set Reference Point 2
                           #--- PUSHB_1   4         ;PUSH Bytes
IP              4          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'paragraph': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   13        ;PUSH Bytes
MDAP[rnd]       13         ;Move Direct Absolute Point
                           #--- PUSHB_2   8 7       ;PUSH Bytes
MIRP[min,black] cvt_7 8    ;Move Indirect Relative Point
                           #--- PUSHB_3   13 8 10   ;PUSH Bytes
CALL            10 8 13    ;CALL function
                           #--- PUSHB_4   64 13 1 9 ;PUSH Bytes
CALL            9 1 13 64  ;CALL function
                           #--- PUSHB_1   10        ;PUSH Bytes
SHP[rp2]        10         ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   14        ;PUSH Bytes
MDAP[rnd]       14         ;Move Direct Absolute Point
                           #--- PUSHB_1   1         ;PUSH Bytes
MDRP[rp0,rnd,white] 1          ;Move Direct Relative Point
                           #--- PUSHB_5   0 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 0 ;CALL function
                           #--- PUSHB_1   0         ;PUSH Bytes
SRP0            0          ;Set Reference Point 0
                           #--- PUSHB_5   5 12 0 7 4 ;PUSH Bytes
CALL            4 7 0 12 5 ;CALL function
                           #--- PUSHB_1   5         ;PUSH Bytes
MDAP[rnd]       5          ;Move Direct Absolute Point
                           #--- PUSHB_1   0         ;PUSH Bytes
SRP0            0          ;Set Reference Point 0
                           #--- PUSHB_2   11 1      ;PUSH Bytes
CALL            1 11       ;CALL function
                           #--- PUSHB_5   10 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 10 ;CALL function
                           #--- PUSHB_2   15 1      ;PUSH Bytes
CALL            1 15       ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'parenleft': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 0 0     ;PUSH Bytes
CALL            0 0 0      ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   14        ;PUSH Bytes
MDAP[rnd]       14         ;Move Direct Absolute Point
                           #--- PUSHB_1   3         ;PUSH Bytes
MDRP[rp0,rnd,white] 3          ;Move Direct Relative Point
                           #--- PUSHB_2   10 12     ;PUSH Bytes
MIRP[min,black] ecstemw 10 ;Move Indirect Relative Point
                           #--- PUSHB_2   15 1      ;PUSH Bytes
CALL            1 15       ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'parenright': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 0 0     ;PUSH Bytes
CALL            0 0 1      ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   14        ;PUSH Bytes
MDAP[rnd]       14         ;Move Direct Absolute Point
                           #--- PUSHB_1   4         ;PUSH Bytes
MDRP[rp0,rnd,white] 4          ;Move Direct Relative Point
                           #--- PUSHB_2   11 12     ;PUSH Bytes
MIRP[min,black] ecstemw 11 ;Move Indirect Relative Point
                           #--- PUSHB_2   15 1      ;PUSH Bytes
CALL            1 15       ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'percent': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   25 1 0    ;PUSH Bytes
CALL            0 1 25     ;CALL function
                           #--- PUSHB_4   15 25 28 14 ;PUSH Bytes
CALL            14 28 25 15 ;CALL function
                           #--- PUSHB_5   40 9 0 33 4 ;PUSH Bytes
CALL            4 33 0 9 40 ;CALL function
                           #--- PUSHB_1   46        ;PUSH Bytes
MDAP[rnd]       46         ;Move Direct Absolute Point
                           #--- PUSHB_5   34 9 0 33 4 ;PUSH Bytes
CALL            4 33 0 9 34 ;CALL function
                           #--- PUSHB_4   0 34 46 8 ;PUSH Bytes
CALL            8 46 34 0  ;CALL function
                           #--- PUSHB_5   12 8 0 49 4 ;PUSH Bytes
CALL            4 49 0 8 12 ;CALL function
                           #--- PUSHB_1   18        ;PUSH Bytes
MDAP[rnd]       18         ;Move Direct Absolute Point
                           #--- PUSHB_5   6 9 0 33 4 ;PUSH Bytes
CALL            4 33 0 9 6 ;CALL function
                           #--- PUSHB_1   26        ;PUSH Bytes
SHP[rp2]        26         ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   52        ;PUSH Bytes
MDAP[rnd]       52         ;Move Direct Absolute Point
                           #--- PUSHB_1   3         ;PUSH Bytes
MDRP[rp0,rnd,white] 3          ;Move Direct Relative Point
                           #--- PUSHB_5   21 10 0 30 4 ;PUSH Bytes
CALL            4 30 0 10 21 ;CALL function
                           #--- PUSHB_1   21        ;PUSH Bytes
SRP0            21         ;Set Reference Point 0
                           #--- PUSHB_2   15 1      ;PUSH Bytes
CALL            1 15       ;CALL function
                           #--- PUSHB_5   9 10 0 30 4 ;PUSH Bytes
CALL            4 30 0 10 9 ;CALL function
                           #--- PUSHB_1   9         ;PUSH Bytes
SRP0            9          ;Set Reference Point 0
                           #--- PUSHB_2   31 1      ;PUSH Bytes
CALL            1 31       ;CALL function
                           #--- PUSHB_5   49 10 0 30 4 ;PUSH Bytes
CALL            4 30 0 10 49 ;CALL function
                           #--- PUSHB_1   49        ;PUSH Bytes
SRP0            49         ;Set Reference Point 0
                           #--- PUSHB_2   43 1      ;PUSH Bytes
CALL            1 43       ;CALL function
                           #--- PUSHB_5   37 10 0 30 4 ;PUSH Bytes
CALL            4 30 0 10 37 ;CALL function
                           #--- PUSHB_2   53 1      ;PUSH Bytes
CALL            1 53       ;CALL function
                           #--- PUSHB_2   15 21     ;PUSH Bytes
SRP1            21         ;Set Reference Point 1
SRP2            15         ;Set Reference Point 2
                           #--- PUSHB_3   6 0 25    ;PUSH Bytes
IP              25         ;Interpolate Point
IP              0          ;Interpolate Point
IP              6          ;Interpolate Point
                           #--- PUSHB_1   9         ;PUSH Bytes
SRP1            9          ;Set Reference Point 1
                           #--- PUSHB_1   24        ;PUSH Bytes
IP              24         ;Interpolate Point
                           #--- PUSHB_2   49 31     ;PUSH Bytes
SRP1            31         ;Set Reference Point 1
SRP2            49         ;Set Reference Point 2
                           #--- PUSHB_1   26        ;PUSH Bytes
IP              26         ;Interpolate Point
                           #--- PUSHB_1   43        ;PUSH Bytes
SRP1            43         ;Set Reference Point 1
                           #--- PUSHB_3   28 34 27  ;PUSH Bytes
IP              27         ;Interpolate Point
IP              34         ;Interpolate Point
IP              28         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   46 40     ;PUSH Bytes
SRP1            40         ;Set Reference Point 1
SRP2            46         ;Set Reference Point 2
                           #--- PUSHB_2   31 37     ;PUSH Bytes
IP              37         ;Interpolate Point
IP              31         ;Interpolate Point
                           #--- PUSHB_2   18 12     ;PUSH Bytes
SRP1            12         ;Set Reference Point 1
SRP2            18         ;Set Reference Point 2
                           #--- PUSHB_1   3         ;PUSH Bytes
IP              3          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'period': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_2   2 6       ;PUSH Bytes
MIRP[min,black] estemtc 2  ;Move Indirect Relative Point
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_2   2 6       ;PUSH Bytes
MIRP[min,black] estemtc 2  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   4         ;PUSH Bytes
MDAP[rnd]       4          ;Move Direct Absolute Point
                           #--- PUSHB_1   1         ;PUSH Bytes
MDRP[rp0,rnd,white] 1          ;Move Direct Relative Point
                           #--- PUSHB_2   0 12      ;PUSH Bytes
MIRP[min,black] ecstemw 0  ;Move Indirect Relative Point
                           #--- PUSHB_2   0 12      ;PUSH Bytes
MIRP[min,black] ecstemw 0  ;Move Indirect Relative Point
                           #--- PUSHB_2   5 1       ;PUSH Bytes
CALL            1 5        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'periodcentered': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   1         ;PUSH Bytes
MDAP[rnd]       1          ;Move Direct Absolute Point
                           #--- PUSHB_5   2 6 0 22 4 ;PUSH Bytes
CALL            4 22 0 6 2 ;CALL function
                           #--- PUSHB_5   2 6 0 22 4 ;PUSH Bytes
CALL            4 22 0 6 2 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   4         ;PUSH Bytes
MDAP[rnd]       4          ;Move Direct Absolute Point
                           #--- PUSHB_1   1         ;PUSH Bytes
MDRP[rp0,rnd,white] 1          ;Move Direct Relative Point
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   5 1       ;PUSH Bytes
CALL            1 5        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'perthousand': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   16 1 0    ;PUSH Bytes
CALL            0 1 16     ;CALL function
                           #--- PUSHB_4   24 16 22 14 ;PUSH Bytes
CALL            14 22 16 24 ;CALL function
                           #--- PUSHB_1   64        ;PUSH Bytes
SHP[rp1]        64         ;SHift Point using reference point
                           #--- PUSHB_2   56 7      ;PUSH Bytes
MIRP[min,black] cvt_7 56   ;Move Indirect Relative Point
                           #--- PUSHB_1   85        ;PUSH Bytes
SHP[rp2]        85         ;SHift Point using reference point
                           #--- PUSHB_1   49        ;PUSH Bytes
MDAP[rnd]       49         ;Move Direct Absolute Point
                           #--- PUSHB_1   77        ;PUSH Bytes
SHP[rp1]        77         ;SHift Point using reference point
                           #--- PUSHB_2   29 7      ;PUSH Bytes
MIRP[min,black] cvt_7 29   ;Move Indirect Relative Point
                           #--- PUSHB_1   71        ;PUSH Bytes
SHP[rp2]        71         ;SHift Point using reference point
                           #--- PUSHB_4   41 29 49 8 ;PUSH Bytes
CALL            8 49 29 41 ;CALL function
                           #--- PUSHB_2   4 7       ;PUSH Bytes
MIRP[min,black] cvt_7 4    ;Move Indirect Relative Point
                           #--- PUSHB_1   36        ;PUSH Bytes
MDAP[rnd]       36         ;Move Direct Absolute Point
                           #--- PUSHB_2   11 7      ;PUSH Bytes
MIRP[min,black] cvt_7 11   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   89        ;PUSH Bytes
MDAP[rnd]       89         ;Move Direct Absolute Point
                           #--- PUSHB_1   8         ;PUSH Bytes
MDRP[rp0,rnd,white] 8          ;Move Direct Relative Point
                           #--- PUSHB_5   38 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 38 ;CALL function
                           #--- PUSHB_1   38        ;PUSH Bytes
SRP0            38         ;Set Reference Point 0
                           #--- PUSHB_2   32 1      ;PUSH Bytes
CALL            1 32       ;CALL function
                           #--- PUSHB_5   0 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 0 ;CALL function
                           #--- PUSHB_1   0         ;PUSH Bytes
SRP0            0          ;Set Reference Point 0
                           #--- PUSHB_2   26 1      ;PUSH Bytes
CALL            1 26       ;CALL function
                           #--- PUSHB_5   52 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 52 ;CALL function
                           #--- PUSHB_1   52        ;PUSH Bytes
SRP0            52         ;Set Reference Point 0
                           #--- PUSHB_2   45 1      ;PUSH Bytes
CALL            1 45       ;CALL function
                           #--- PUSHB_5   18 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 18 ;CALL function
                           #--- PUSHB_1   18        ;PUSH Bytes
SRP0            18         ;Set Reference Point 0
                           #--- PUSHB_2   68 1      ;PUSH Bytes
CALL            1 68       ;CALL function
                           #--- PUSHB_5   81 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 81 ;CALL function
                           #--- PUSHB_1   81        ;PUSH Bytes
SRP0            81         ;Set Reference Point 0
                           #--- PUSHB_2   74 1      ;PUSH Bytes
CALL            1 74       ;CALL function
                           #--- PUSHB_5   60 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 60 ;CALL function
                           #--- PUSHB_2   90 1      ;PUSH Bytes
CALL            1 90       ;CALL function
                           #--- PUSHB_2   32 38     ;PUSH Bytes
SRP1            38         ;Set Reference Point 1
SRP2            32         ;Set Reference Point 2
                           #--- PUSHB_3   11 4 16   ;PUSH Bytes
IP              16         ;Interpolate Point
IP              4          ;Interpolate Point
IP              11         ;Interpolate Point
                           #--- PUSHB_1   0         ;PUSH Bytes
SRP1            0          ;Set Reference Point 1
                           #--- PUSHB_1   15        ;PUSH Bytes
IP              15         ;Interpolate Point
                           #--- PUSHB_2   52 26     ;PUSH Bytes
SRP1            26         ;Set Reference Point 1
SRP2            52         ;Set Reference Point 2
                           #--- PUSHB_1   17        ;PUSH Bytes
IP              17         ;Interpolate Point
                           #--- PUSHB_1   45        ;PUSH Bytes
SRP1            45         ;Set Reference Point 1
                           #--- PUSHB_3   22 29 14  ;PUSH Bytes
IP              14         ;Interpolate Point
IP              29         ;Interpolate Point
IP              22         ;Interpolate Point
                           #--- PUSHB_2   74 81     ;PUSH Bytes
SRP1            81         ;Set Reference Point 1
SRP2            74         ;Set Reference Point 2
                           #--- PUSHB_2   71 64     ;PUSH Bytes
IP              64         ;Interpolate Point
IP              71         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   4 56      ;PUSH Bytes
SRP1            56         ;Set Reference Point 1
SRP2            4          ;Set Reference Point 2
                           #--- PUSHB_8   18 26 45 52 60 68 74 81 ;PUSH Bytes
                           #--- DEPTH     #8        ;DEPTH of the stack
SLOOP           8          ;Set LOOP variable
IP              81 74 68 60 52 45 26 18 ;Interpolate Point
                           #--- PUSHB_2   36 29     ;PUSH Bytes
SRP1            29         ;Set Reference Point 1
SRP2            36         ;Set Reference Point 2
                           #--- PUSHB_4   8 0 32 38 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              38 32 0 8  ;Interpolate Point
                           #--- PUSHB_1   11        ;PUSH Bytes
SRP1            11         ;Set Reference Point 1
                           #--- PUSHB_2   14 17     ;PUSH Bytes
IP              17         ;Interpolate Point
IP              14         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'plus': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   3         ;PUSH Bytes
MDAP[rnd]       3          ;Move Direct Absolute Point
                           #--- PUSHB_1   10        ;PUSH Bytes
SHP[rp1]        10         ;SHift Point using reference point
                           #--- PUSHB_2   4 6       ;PUSH Bytes
MIRP[min,black] estemtc 4  ;Move Indirect Relative Point
                           #--- PUSHB_1   8         ;PUSH Bytes
SHP[rp2]        8          ;SHift Point using reference point
                           #--- PUSHB_3   3 4 10    ;PUSH Bytes
CALL            10 4 3     ;CALL function
                           #--- PUSHB_4   64 3 1 9  ;PUSH Bytes
CALL            9 1 3 64   ;CALL function
                           #--- PUSHB_3   4 3 10    ;PUSH Bytes
CALL            10 3 4     ;CALL function
                           #--- PUSHB_4   64 4 6 9  ;PUSH Bytes
CALL            9 6 4 64   ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   12        ;PUSH Bytes
MDAP[rnd]       12         ;Move Direct Absolute Point
                           #--- PUSHB_1   1         ;PUSH Bytes
MDRP[rp0,rnd,white] 1          ;Move Direct Relative Point
                           #--- PUSHB_1   5         ;PUSH Bytes
SHP[rp2]        5          ;SHift Point using reference point
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_1   7         ;PUSH Bytes
SHP[rp2]        7          ;SHift Point using reference point
                           #--- PUSHB_3   0 1 10    ;PUSH Bytes
CALL            10 1 0     ;CALL function
                           #--- PUSHB_4   64 0 10 9 ;PUSH Bytes
CALL            9 10 0 64  ;CALL function
                           #--- PUSHB_3   1 0 10    ;PUSH Bytes
CALL            10 0 1     ;CALL function
                           #--- PUSHB_4   64 1 3 9  ;PUSH Bytes
CALL            9 3 1 64   ;CALL function
                           #--- PUSHB_2   13 1      ;PUSH Bytes
CALL            1 13       ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'plusminus': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   1         ;PUSH Bytes
MDAP[rnd]       1          ;Move Direct Absolute Point
                           #--- PUSHB_5   2 8 0 65 4 ;PUSH Bytes
CALL            4 65 0 8 2 ;CALL function
                           #--- PUSHB_1   14        ;PUSH Bytes
SHP[rp2]        14         ;SHift Point using reference point
                           #--- PUSHB_1   5         ;PUSH Bytes
MDAP[rnd]       5          ;Move Direct Absolute Point
                           #--- PUSHB_1   12        ;PUSH Bytes
SHP[rp1]        12         ;SHift Point using reference point
                           #--- PUSHB_5   6 8 0 65 4 ;PUSH Bytes
CALL            4 65 0 8 6 ;CALL function
                           #--- PUSHB_1   10        ;PUSH Bytes
SHP[rp2]        10         ;SHift Point using reference point
                           #--- PUSHB_3   6 5 10    ;PUSH Bytes
CALL            10 5 6     ;CALL function
                           #--- PUSHB_4   64 6 8 9  ;PUSH Bytes
CALL            9 8 6 64   ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   16        ;PUSH Bytes
MDAP[rnd]       16         ;Move Direct Absolute Point
                           #--- PUSHB_1   3         ;PUSH Bytes
MDRP[rp0,rnd,white] 3          ;Move Direct Relative Point
                           #--- PUSHB_1   7         ;PUSH Bytes
SHP[rp2]        7          ;SHift Point using reference point
                           #--- PUSHB_5   14 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 14 ;CALL function
                           #--- PUSHB_1   9         ;PUSH Bytes
SHP[rp2]        9          ;SHift Point using reference point
                           #--- PUSHB_3   14 3 10   ;PUSH Bytes
CALL            10 3 14    ;CALL function
                           #--- PUSHB_4   64 14 0 9 ;PUSH Bytes
CALL            9 0 14 64  ;CALL function
                           #--- PUSHB_1   11        ;PUSH Bytes
SHP[rp2]        11         ;SHift Point using reference point
                           #--- PUSHB_3   3 14 10   ;PUSH Bytes
CALL            10 14 3    ;CALL function
                           #--- PUSHB_4   64 3 1 9  ;PUSH Bytes
CALL            9 1 3 64   ;CALL function
                           #--- PUSHB_1   5         ;PUSH Bytes
SHP[rp2]        5          ;SHift Point using reference point
                           #--- PUSHB_2   17 1      ;PUSH Bytes
CALL            1 17       ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'q': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   5 1 0     ;PUSH Bytes
CALL            0 1 5      ;CALL function
                           #--- PUSHB_2   17 6      ;PUSH Bytes
MIRP[min,black] estemtc 17 ;Move Indirect Relative Point
                           #--- PUSHB_3   5 17 10   ;PUSH Bytes
CALL            10 17 5    ;CALL function
                           #--- PUSHB_4   64 5 1 9  ;PUSH Bytes
CALL            9 1 5 64   ;CALL function
                           #--- PUSHB_3   15 3 0    ;PUSH Bytes
CALL            0 3 15     ;CALL function
                           #--- PUSHB_3   11 3 0    ;PUSH Bytes
CALL            0 3 11     ;CALL function
                           #--- PUSHB_2   23 6      ;PUSH Bytes
MIRP[min,black] estemtc 23 ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   29        ;PUSH Bytes
#MDAP[rnd]       29         ;Move Direct Absolute Point
#                           #--- PUSHB_1   8         ;PUSH Bytes
#MDRP[rp0,rnd,white] 8          ;Move Direct Relative Point
#                           #--- PUSHB_2   26 12     ;PUSH Bytes
#MIRP[min,black] ecstemw 26 ;Move Indirect Relative Point
#                           #--- PUSHB_1   26        ;PUSH Bytes
#SRP0            26         ;Set Reference Point 0
#                           #--- PUSHB_2   20 1      ;PUSH Bytes
#CALL            1 20       ;CALL function
#                           #--- PUSHB_2   1 14      ;PUSH Bytes
#SHP[rp2]        14         ;SHift Point using reference point
#SHP[rp2]        1          ;SHift Point using reference point
#                           #--- PUSHB_2   16 10     ;PUSH Bytes
#MIRP[min,black] estemw 16  ;Move Indirect Relative Point
#                           #--- PUSHB_2   30 1      ;PUSH Bytes
#CALL            1 30       ;CALL function
#                           #--- PUSHB_2   20 26     ;PUSH Bytes
#SRP1            26         ;Set Reference Point 1
#SRP2            20         ;Set Reference Point 2
#                           #--- PUSHB_2   5 11      ;PUSH Bytes
#IP              11         ;Interpolate Point
#IP              5          ;Interpolate Point
u_x2(29,8,'estemwc',26, (1,20,14),'estemw',0, 30)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   17 5      ;PUSH Bytes
SRP1            5          ;Set Reference Point 1
SRP2            17         ;Set Reference Point 2
                           #--- PUSHB_1   2         ;PUSH Bytes
IP              2          ;Interpolate Point
                           #--- PUSHB_1   23        ;PUSH Bytes
SRP1            23         ;Set Reference Point 1
                           #--- PUSHB_1   8         ;PUSH Bytes
IP              8          ;Interpolate Point
                           #--- PUSHB_1   15        ;PUSH Bytes
SRP2            15         ;Set Reference Point 2
                           #--- PUSHB_1   14        ;PUSH Bytes
IP              14         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'quotedbl': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   3 5 0     ;PUSH Bytes
CALL            0 5 3      ;CALL function
                           #--- PUSHB_1   9         ;PUSH Bytes
SHP[rp1]        9          ;SHift Point using reference point
                           #--- PUSHB_5   1 6 0 9 4 ;PUSH Bytes
CALL            4 9 0 6 1  ;CALL function
                           #--- PUSHB_1   6         ;PUSH Bytes
SHP[rp2]        6          ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   12        ;PUSH Bytes
MDAP[rnd]       12         ;Move Direct Absolute Point
                           #--- PUSHB_1   2         ;PUSH Bytes
MDRP[rp0,rnd,white] 2          ;Move Direct Relative Point
                           #--- PUSHB_2   5 10      ;PUSH Bytes
MIRP[min,black] estemw 5   ;Move Indirect Relative Point
                           #--- PUSHB_4   0 5 2 8   ;PUSH Bytes
CALL            8 2 5 0    ;CALL function
                           #--- PUSHB_5   1 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 1 ;CALL function
                           #--- PUSHB_1   1         ;PUSH Bytes
MDAP[rnd]       1          ;Move Direct Absolute Point
                           #--- PUSHB_5   0 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 0 ;CALL function
                           #--- PUSHB_1   5         ;PUSH Bytes
SRP0            5          ;Set Reference Point 0
                           #--- PUSHB_2   8 1       ;PUSH Bytes
CALL            1 8        ;CALL function
                           #--- PUSHB_2   11 10     ;PUSH Bytes
MIRP[min,black] estemw 11  ;Move Indirect Relative Point
                           #--- PUSHB_4   6 11 8 8  ;PUSH Bytes
CALL            8 8 11 6   ;CALL function
                           #--- PUSHB_5   7 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 7 ;CALL function
                           #--- PUSHB_1   7         ;PUSH Bytes
MDAP[rnd]       7          ;Move Direct Absolute Point
                           #--- PUSHB_5   6 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 6 ;CALL function
                           #--- PUSHB_2   13 1      ;PUSH Bytes
CALL            1 13       ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'quotedblbase': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   6         ;PUSH Bytes
MDAP[rnd]       6          ;Move Direct Absolute Point
                           #--- PUSHB_1   1         ;PUSH Bytes
SHP[rp1]        1          ;SHift Point using reference point
                           #--- PUSHB_5   7 6 0 8 4 ;PUSH Bytes
CALL            4 8 0 6 7  ;CALL function
                           #--- PUSHB_1   3         ;PUSH Bytes
SHP[rp2]        3          ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   8         ;PUSH Bytes
MDAP[rnd]       8          ;Move Direct Absolute Point
                           #--- PUSHB_2   9 1       ;PUSH Bytes
CALL            1 9        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   7 6       ;PUSH Bytes
SRP1            6          ;Set Reference Point 1
SRP2            7          ;Set Reference Point 2
                           #--- PUSHB_1   0         ;PUSH Bytes
IP              0          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'quotedblleft': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   4         ;PUSH Bytes
MDAP[rnd]       4          ;Move Direct Absolute Point
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_5   2 6 0 8 4 ;PUSH Bytes
CALL            4 8 0 6 2  ;CALL function
                           #--- PUSHB_1   6         ;PUSH Bytes
SHP[rp2]        6          ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   8         ;PUSH Bytes
MDAP[rnd]       8          ;Move Direct Absolute Point
                           #--- PUSHB_2   9 1       ;PUSH Bytes
CALL            1 9        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'quotedblright': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   6         ;PUSH Bytes
MDAP[rnd]       6          ;Move Direct Absolute Point
                           #--- PUSHB_1   1         ;PUSH Bytes
SHP[rp1]        1          ;SHift Point using reference point
                           #--- PUSHB_5   7 6 0 8 4 ;PUSH Bytes
CALL            4 8 0 6 7  ;CALL function
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp2]        0          ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   8         ;PUSH Bytes
MDAP[rnd]       8          ;Move Direct Absolute Point
                           #--- PUSHB_2   9 1       ;PUSH Bytes
CALL            1 9        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'quoteleft': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   1         ;PUSH Bytes
MDAP[rnd]       1          ;Move Direct Absolute Point
                           #--- PUSHB_5   3 6 0 8 4 ;PUSH Bytes
CALL            4 8 0 6 3  ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   4         ;PUSH Bytes
MDAP[rnd]       4          ;Move Direct Absolute Point
                           #--- PUSHB_1   2         ;PUSH Bytes
MDRP[rp0,rnd,white] 2          ;Move Direct Relative Point
                           #--- PUSHB_5   0 12 0 10 4 ;PUSH Bytes
CALL            4 10 0 12 0 ;CALL function
                           #--- PUSHB_2   5 1       ;PUSH Bytes
CALL            1 5        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'quotereversed': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   2         ;PUSH Bytes
MDAP[rnd]       2          ;Move Direct Absolute Point
                           #--- PUSHB_5   3 6 0 8 4 ;PUSH Bytes
CALL            4 8 0 6 3  ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   4         ;PUSH Bytes
MDAP[rnd]       4          ;Move Direct Absolute Point
                           #--- PUSHB_1   2         ;PUSH Bytes
MDRP[rp0,rnd,white] 2          ;Move Direct Relative Point
                           #--- PUSHB_5   0 12 0 11 4 ;PUSH Bytes
CALL            4 11 0 12 0 ;CALL function
                           #--- PUSHB_2   5 1       ;PUSH Bytes
CALL            1 5        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   3 2       ;PUSH Bytes
SRP1            2          ;Set Reference Point 1
SRP2            3          ;Set Reference Point 2
                           #--- PUSHB_1   0         ;PUSH Bytes
IP              0          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'quoteright': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   2         ;PUSH Bytes
MDAP[rnd]       2          ;Move Direct Absolute Point
                           #--- PUSHB_5   3 6 0 8 4 ;PUSH Bytes
CALL            4 8 0 6 3  ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   4         ;PUSH Bytes
MDAP[rnd]       4          ;Move Direct Absolute Point
                           #--- PUSHB_1   2         ;PUSH Bytes
MDRP[rp0,rnd,white] 2          ;Move Direct Relative Point
                           #--- PUSHB_5   0 12 0 10 4 ;PUSH Bytes
CALL            4 10 0 12 0 ;CALL function
                           #--- PUSHB_2   5 1       ;PUSH Bytes
CALL            1 5        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'quotesinglbase': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   2         ;PUSH Bytes
MDAP[rnd]       2          ;Move Direct Absolute Point
                           #--- PUSHB_5   3 6 0 8 4 ;PUSH Bytes
CALL            4 8 0 6 3  ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   4         ;PUSH Bytes
MDAP[rnd]       4          ;Move Direct Absolute Point
                           #--- PUSHB_1   2         ;PUSH Bytes
MDRP[rp0,rnd,white] 2          ;Move Direct Relative Point
                           #--- PUSHB_5   0 12 0 11 4 ;PUSH Bytes
CALL            4 11 0 12 0 ;CALL function
                           #--- PUSHB_2   5 1       ;PUSH Bytes
CALL            1 5        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   3 2       ;PUSH Bytes
SRP1            2          ;Set Reference Point 1
SRP2            3          ;Set Reference Point 2
                           #--- PUSHB_1   0         ;PUSH Bytes
IP              0          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'quotesingle': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   3 5 0     ;PUSH Bytes
CALL            0 5 3      ;CALL function
                           #--- PUSHB_5   1 6 0 8 4 ;PUSH Bytes
CALL            4 8 0 6 1  ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   6         ;PUSH Bytes
MDAP[rnd]       6          ;Move Direct Absolute Point
                           #--- PUSHB_1   2         ;PUSH Bytes
MDRP[rp0,rnd,white] 2          ;Move Direct Relative Point
                           #--- PUSHB_2   5 12      ;PUSH Bytes
MIRP[min,black] ecstemw 5  ;Move Indirect Relative Point
                           #--- PUSHB_2   5 12      ;PUSH Bytes
MIRP[min,black] ecstemw 5  ;Move Indirect Relative Point
                           #--- PUSHB_4   1 5 2 8   ;PUSH Bytes
CALL            8 2 5 1    ;CALL function
                           #--- PUSHB_5   0 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 0 ;CALL function
                           #--- PUSHB_2   7 1       ;PUSH Bytes
CALL            1 7        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'r': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_3   1 3 0     ;PUSH Bytes
CALL            0 3 1      ;CALL function
                           #--- PUSHB_3   6 3 0     ;PUSH Bytes
CALL            0 3 6      ;CALL function
                           #--- PUSHB_2   13 6      ;PUSH Bytes
MIRP[min,black] estemtc 13 ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   18        ;PUSH Bytes
#MDAP[rnd]       18         ;Move Direct Absolute Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#MDRP[rp0,rnd,white] 0          ;Move Direct Relative Point
#                           #--- PUSHB_2   17 10     ;PUSH Bytes
#MIRP[min,black] estemw 17  ;Move Indirect Relative Point
#                           #--- PUSHB_1   2         ;PUSH Bytes
#SHP[rp2]        2          ;SHift Point using reference point
#                           #--- PUSHB_2   19 1      ;PUSH Bytes
#CALL            1 19       ;CALL function
u_x1(18, 0,'estemw',(17,3), 19)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   13 0      ;PUSH Bytes
SRP1            0          ;Set Reference Point 1
SRP2            13         ;Set Reference Point 2
                           #--- PUSHB_1   10        ;PUSH Bytes
IP              10         ;Interpolate Point
                           #--- PUSHB_1   1         ;PUSH Bytes
SRP1            1          ;Set Reference Point 1
                           #--- PUSHB_2   3 9       ;PUSH Bytes
IP              9          ;Interpolate Point
IP              3          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    's': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   33 1 0    ;PUSH Bytes
CALL            0 1 33     ;CALL function
                           #--- PUSHB_2   4 6       ;PUSH Bytes
MIRP[min,black] estemtc 4  ;Move Indirect Relative Point
                           #--- PUSHB_3   4 33 10   ;PUSH Bytes
CALL            10 33 4    ;CALL function
                           #--- PUSHB_4   64 4 0 9  ;PUSH Bytes
CALL            9 0 4 64   ;CALL function
                           #--- PUSHB_3   15 3 0    ;PUSH Bytes
CALL            0 3 15     ;CALL function
                           #--- PUSHB_2   22 6      ;PUSH Bytes
MIRP[min,black] estemtc 22 ;Move Indirect Relative Point
                           #--- PUSHB_3   22 15 10  ;PUSH Bytes
CALL            10 15 22   ;CALL function
                           #--- PUSHB_4   64 22 19 9 ;PUSH Bytes
CALL            9 19 22 64 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   36        ;PUSH Bytes
#MDAP[rnd]       36         ;Move Direct Absolute Point
#                           #--- PUSHB_1   12        ;PUSH Bytes
#MDRP[rp0,rnd,white] 12         ;Move Direct Relative Point
#                           #--- PUSHB_2   25 10     ;PUSH Bytes
#MIRP[min,black] estemw 25  ;Move Indirect Relative Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#DUP             0          ;DUPlicate top stack element
#MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
#SRP1            &_DUP_2    ;Set Reference Point 1
#                           #--- PUSHB_2   1 10      ;PUSH Bytes
#MIRP[min,black] estemw 1   ;Move Indirect Relative Point
#                           #--- PUSHB_1   25        ;PUSH Bytes
#SRP0            25         ;Set Reference Point 0
#                           #--- PUSHB_2   7 1       ;PUSH Bytes
#CALL            1 7        ;CALL function
#                           #--- PUSHB_2   30 10     ;PUSH Bytes
#MIRP[min,black] estemw 30  ;Move Indirect Relative Point
#                           #--- PUSHB_2   37 1      ;PUSH Bytes
#CALL            1 37       ;CALL function
#                           #--- PUSHB_1   54        ;PUSH Bytes
#SMD             54         ;Set Minimum Distance
#                           #--- PUSHB_2   11 9      ;PUSH Bytes
#SDPVTL[orthog]  9 11       ;Set Dual Projection Vector To Line
#                           #--- PUSHB_1   11        ;PUSH Bytes
#MDAP[no-rnd]    11         ;Move Direct Absolute Point
#                           #--- PUSHB_1   9         ;PUSH Bytes
#MDRP[grey]      9          ;Move Direct Relative Point
#                           #--- PUSHB_2   27 17     ;PUSH Bytes
#MIRP[rp0,min,black] cvt_17 27  ;Move Indirect Relative Point
#                           #--- PUSHB_1   29        ;PUSH Bytes
#MDRP[grey]      29         ;Move Direct Relative Point
#                           #--- PUSHB_1   11        ;PUSH Bytes
#SRP0            11         ;Set Reference Point 0
#                           #--- PUSHB_4   10 11 9 19 ;PUSH Bytes
#CALL            19 9 11 10 ;CALL function
#                           #--- PUSHB_1   27        ;PUSH Bytes
#SRP0            27         ;Set Reference Point 0
#                           #--- PUSHB_4   28 27 29 19 ;PUSH Bytes
#CALL            19 29 27 28 ;CALL function
#                           #--- PUSHB_3   28 27 29  ;PUSH Bytes
#DUP             29         ;DUPlicate top stack element
#ROLL            &_DUP_1 &_DUP_2 27 ;ROLL the top three stack elements
#DUP             &_ROLL_1   ;DUPlicate top stack element
#ROLL            &_DUP_1 &_DUP_2 &_ROLL_2 ;ROLL the top three stack elements
#SWAP            &_ROLL_1 &_ROLL_2 ;SWAP the top two elements on the stack
#SPVTL[parallel] &_SWAP_1 &_SWAP_2 ;Set Projection Vector To Line
#SFVTPV                     ;Set Freedom Vector To Projection Vector
#SRP1            &_ROLL_3   ;Set Reference Point 1
#SRP2            &_ROLL_3   ;Set Reference Point 2
#IP              28         ;Interpolate Point
#                           #--- PUSHB_3   10 11 9   ;PUSH Bytes
#SRP1            9          ;Set Reference Point 1
#SRP2            11         ;Set Reference Point 2
#IP              10         ;Interpolate Point
u_x2(36, 0,'estemtc',1, 7,'estemwc',30, 37)
srp0    0
mdrp[rp0,rnd,grey]  12
mirp[min,black] estemw 25
srp0    7
mdrp[rp0,rnd,grey]  19
mirp[min,black] estemtc 18
srp1    25
srp2    30
ip  27
ip  28
srp1    12
srp2    7
ip  10
ip  9
#SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_4   9 10 27 28 ;PUSH Bytes
#MDAP[no-rnd]    28         ;Move Direct Absolute Point
#MDAP[no-rnd]    27         ;Move Direct Absolute Point
#MDAP[no-rnd]    10         ;Move Direct Absolute Point
#MDAP[no-rnd]    9          ;Move Direct Absolute Point
#SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_4   9 10 27 28 ;PUSH Bytes
#MDAP[no-rnd]    28         ;Move Direct Absolute Point
#MDAP[no-rnd]    27         ;Move Direct Absolute Point
#MDAP[no-rnd]    10         ;Move Direct Absolute Point
#MDAP[no-rnd]    9          ;Move Direct Absolute Point
#                           #--- PUSHB_1   64        ;PUSH Bytes
#SMD             64         ;Set Minimum Distance
#SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_2   12 0      ;PUSH Bytes
#SRP1            0          ;Set Reference Point 1
#SRP2            12         ;Set Reference Point 2
#                           #--- PUSHB_1   35        ;PUSH Bytes
#IP              35         ;Interpolate Point
#                           #--- PUSHB_2   7 25      ;PUSH Bytes
#SRP1            25         ;Set Reference Point 1
#SRP2            7          ;Set Reference Point 2
#                           #--- PUSHB_4   4 15 19 33 ;PUSH Bytes
#                           #--- DEPTH     #4        ;DEPTH of the stack
#SLOOP           4          ;Set LOOP variable
#IP              33 19 15 4 ;Interpolate Point
#                           #--- PUSHB_1   30        ;PUSH Bytes
#SRP1            30         ;Set Reference Point 1
#                           #--- PUSHB_2   17 18     ;PUSH Bytes
#IP              18         ;Interpolate Point
#IP              17         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   22 4      ;PUSH Bytes
#SRP1            4          ;Set Reference Point 1
#SRP2            22         ;Set Reference Point 2
#                           #--- PUSHB_2   12 30     ;PUSH Bytes
#IP              30         ;Interpolate Point
#IP              12         ;Interpolate Point
srp1    15
srp2    4
ip  28
srp0    28
mirp[min,black] estemtc 9
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'second': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   2         ;PUSH Bytes
MDAP[rnd]       2          ;Move Direct Absolute Point
                           #--- PUSHB_1   5         ;PUSH Bytes
SHP[rp1]        5          ;SHift Point using reference point
                           #--- PUSHB_5   3 6 0 7 4 ;PUSH Bytes
CALL            4 7 0 6 3  ;CALL function
                           #--- PUSHB_1   7         ;PUSH Bytes
SHP[rp2]        7          ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   8         ;PUSH Bytes
MDAP[rnd]       8          ;Move Direct Absolute Point
                           #--- PUSHB_2   9 1       ;PUSH Bytes
CALL            1 9        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   3 2       ;PUSH Bytes
SRP1            2          ;Set Reference Point 1
SRP2            3          ;Set Reference Point 2
                           #--- PUSHB_1   4         ;PUSH Bytes
IP              4          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'section': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   16        ;PUSH Bytes
MDAP[rnd]       16         ;Move Direct Absolute Point
                           #--- PUSHB_5   24 8 0 50 4 ;PUSH Bytes
CALL            4 50 0 8 24 ;CALL function
                           #--- PUSHB_3   24 16 10  ;PUSH Bytes
CALL            10 16 24   ;CALL function
                           #--- PUSHB_4   64 24 21 9 ;PUSH Bytes
CALL            9 21 24 64 ;CALL function
                           #--- PUSHB_1   52        ;PUSH Bytes
MDAP[rnd]       52         ;Move Direct Absolute Point
                           #--- PUSHB_5   44 8 0 50 4 ;PUSH Bytes
CALL            4 50 0 8 44 ;CALL function
                           #--- PUSHB_3   52 44 10  ;PUSH Bytes
CALL            10 44 52   ;CALL function
                           #--- PUSHB_4   64 52 49 9 ;PUSH Bytes
CALL            9 49 52 64 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   72        ;PUSH Bytes
MDAP[rnd]       72         ;Move Direct Absolute Point
                           #--- PUSHB_1   34        ;PUSH Bytes
MDRP[rp0,rnd,white] 34         ;Move Direct Relative Point
                           #--- PUSHB_5   11 10 0 30 4 ;PUSH Bytes
CALL            4 30 0 10 11 ;CALL function
                           #--- PUSHB_1   41        ;PUSH Bytes
DUP             41         ;DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
SRP1            &_DUP_2    ;Set Reference Point 1
                           #--- PUSHB_5   55 10 0 30 4 ;PUSH Bytes
CALL            4 30 0 10 55 ;CALL function
                           #--- PUSHB_1   11        ;PUSH Bytes
SRP0            11         ;Set Reference Point 0
                           #--- PUSHB_2   3 1       ;PUSH Bytes
CALL            1 3        ;CALL function
                           #--- PUSHB_5   62 10 0 30 4 ;PUSH Bytes
CALL            4 30 0 10 62 ;CALL function
                           #--- PUSHB_1   62        ;PUSH Bytes
SRP0            62         ;Set Reference Point 0
                           #--- PUSHB_1   69        ;PUSH Bytes
DUP             69         ;DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
SRP1            &_DUP_2    ;Set Reference Point 1
                           #--- PUSHB_5   27 10 0 30 4 ;PUSH Bytes
CALL            4 30 0 10 27 ;CALL function
                           #--- PUSHB_1   27        ;PUSH Bytes
MDAP[rnd]       27         ;Move Direct Absolute Point
                           #--- PUSHB_5   69 10 0 30 4 ;PUSH Bytes
CALL            4 30 0 10 69 ;CALL function
                           #--- PUSHB_2   73 1      ;PUSH Bytes
CALL            1 73       ;CALL function
                           #--- PUSHB_1   54        ;PUSH Bytes
SMD             54         ;Set Minimum Distance
                           #--- PUSHB_2   31 30     ;PUSH Bytes
SDPVTL[orthog]  30 31      ;Set Dual Projection Vector To Line
                           #--- PUSHB_1   31        ;PUSH Bytes
MDAP[no-rnd]    31         ;Move Direct Absolute Point
                           #--- PUSHB_1   30        ;PUSH Bytes
MDRP[grey]      30         ;Move Direct Relative Point
                           #--- PUSHB_2   14 19     ;PUSH Bytes
MIRP[rp0,min,black] cvt_19 14  ;Move Indirect Relative Point
                           #--- PUSHB_1   0         ;PUSH Bytes
MDRP[grey]      0          ;Move Direct Relative Point
                           #--- PUSHB_2   8 6       ;PUSH Bytes
SDPVTL[orthog]  6 8        ;Set Dual Projection Vector To Line
                           #--- PUSHB_1   8         ;PUSH Bytes
MDAP[no-rnd]    8          ;Move Direct Absolute Point
                           #--- PUSHB_1   6         ;PUSH Bytes
MDRP[grey]      6          ;Move Direct Relative Point
                           #--- PUSHB_2   58 20     ;PUSH Bytes
MIRP[rp0,min,black] cvt_20 58  ;Move Indirect Relative Point
                           #--- PUSHB_1   60        ;PUSH Bytes
MDRP[grey]      60         ;Move Direct Relative Point
                           #--- PUSHB_1   8         ;PUSH Bytes
SRP0            8          ;Set Reference Point 0
                           #--- PUSHB_4   7 8 6 19  ;PUSH Bytes
CALL            19 6 8 7   ;CALL function
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP0            14         ;Set Reference Point 0
                           #--- PUSHB_4   15 14 0 19 ;PUSH Bytes
CALL            19 0 14 15 ;CALL function
                           #--- PUSHB_1   58        ;PUSH Bytes
SRP0            58         ;Set Reference Point 0
                           #--- PUSHB_4   59 58 60 19 ;PUSH Bytes
CALL            19 60 58 59 ;CALL function
                           #--- PUSHB_3   15 14 0   ;PUSH Bytes
DUP             0          ;DUPlicate top stack element
ROLL            &_DUP_1 &_DUP_2 14 ;ROLL the top three stack elements
DUP             &_ROLL_1   ;DUPlicate top stack element
ROLL            &_DUP_1 &_DUP_2 &_ROLL_2 ;ROLL the top three stack elements
SWAP            &_ROLL_1 &_ROLL_2 ;SWAP the top two elements on the stack
SPVTL[parallel] &_SWAP_1 &_SWAP_2 ;Set Projection Vector To Line
SFVTPV                     ;Set Freedom Vector To Projection Vector
SRP1            &_ROLL_3   ;Set Reference Point 1
SRP2            &_ROLL_3   ;Set Reference Point 2
IP              15         ;Interpolate Point
                           #--- PUSHB_3   59 58 60  ;PUSH Bytes
SRP1            60         ;Set Reference Point 1
SRP2            58         ;Set Reference Point 2
IP              59         ;Interpolate Point
                           #--- PUSHB_3   7 8 6     ;PUSH Bytes
SRP1            6          ;Set Reference Point 1
SRP2            8          ;Set Reference Point 2
IP              7          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- NPUSHB    10 0 6 7 8 14 15 30 31 58 59 ;PUSH N Bytes
MDAP[no-rnd]    59         ;Move Direct Absolute Point
MDAP[no-rnd]    58         ;Move Direct Absolute Point
MDAP[no-rnd]    31         ;Move Direct Absolute Point
MDAP[no-rnd]    30         ;Move Direct Absolute Point
MDAP[no-rnd]    15         ;Move Direct Absolute Point
MDAP[no-rnd]    14         ;Move Direct Absolute Point
MDAP[no-rnd]    8          ;Move Direct Absolute Point
MDAP[no-rnd]    7          ;Move Direct Absolute Point
MDAP[no-rnd]    6          ;Move Direct Absolute Point
MDAP[no-rnd]    0          ;Move Direct Absolute Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- NPUSHB    10 0 6 7 8 14 15 30 31 58 59 ;PUSH N Bytes
MDAP[no-rnd]    59         ;Move Direct Absolute Point
MDAP[no-rnd]    58         ;Move Direct Absolute Point
MDAP[no-rnd]    31         ;Move Direct Absolute Point
MDAP[no-rnd]    30         ;Move Direct Absolute Point
MDAP[no-rnd]    15         ;Move Direct Absolute Point
MDAP[no-rnd]    14         ;Move Direct Absolute Point
MDAP[no-rnd]    8          ;Move Direct Absolute Point
MDAP[no-rnd]    7          ;Move Direct Absolute Point
MDAP[no-rnd]    6          ;Move Direct Absolute Point
MDAP[no-rnd]    0          ;Move Direct Absolute Point
                           #--- PUSHB_1   64        ;PUSH Bytes
SMD             64         ;Set Minimum Distance
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   11 41     ;PUSH Bytes
SRP1            41         ;Set Reference Point 1
SRP2            11         ;Set Reference Point 2
                           #--- PUSHB_2   19 21     ;PUSH Bytes
IP              21         ;Interpolate Point
IP              19         ;Interpolate Point
                           #--- PUSHB_1   55        ;PUSH Bytes
SRP1            55         ;Set Reference Point 1
                           #--- PUSHB_2   37 38     ;PUSH Bytes
IP              38         ;Interpolate Point
IP              37         ;Interpolate Point
                           #--- PUSHB_1   27        ;PUSH Bytes
SRP2            27         ;Set Reference Point 2
                           #--- PUSHB_4   16 24 44 52 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              52 44 24 16 ;Interpolate Point
                           #--- PUSHB_1   3         ;PUSH Bytes
SRP1            3          ;Set Reference Point 1
                           #--- PUSHB_2   65 66     ;PUSH Bytes
IP              66         ;Interpolate Point
IP              65         ;Interpolate Point
                           #--- PUSHB_1   69        ;PUSH Bytes
SRP2            69         ;Set Reference Point 2
                           #--- PUSHB_2   47 49     ;PUSH Bytes
IP              49         ;Interpolate Point
IP              47         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   24 16     ;PUSH Bytes
SRP1            16         ;Set Reference Point 1
SRP2            24         ;Set Reference Point 2
                           #--- PUSHB_1   19        ;PUSH Bytes
IP              19         ;Interpolate Point
                           #--- PUSHB_1   52        ;PUSH Bytes
SRP1            52         ;Set Reference Point 1
                           #--- PUSHB_2   41 69     ;PUSH Bytes
IP              69         ;Interpolate Point
IP              41         ;Interpolate Point
                           #--- PUSHB_1   44        ;PUSH Bytes
SRP2            44         ;Set Reference Point 2
                           #--- PUSHB_1   47        ;PUSH Bytes
IP              47         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'semicolon': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   9 1 0     ;PUSH Bytes
CALL            0 1 9      ;CALL function
                           #--- PUSHB_2   10 9      ;PUSH Bytes
MIRP[min,black] estemt 10  ;Move Indirect Relative Point
                           #--- PUSHB_3   2 3 0     ;PUSH Bytes
CALL            0 3 2      ;CALL function
                           #--- PUSHB_2   1 6       ;PUSH Bytes
MIRP[min,black] estemtc 1  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   15        ;PUSH Bytes
MDAP[rnd]       15         ;Move Direct Absolute Point
                           #--- PUSHB_1   9         ;PUSH Bytes
MDRP[rp0,rnd,white] 9          ;Move Direct Relative Point
                           #--- PUSHB_1   1         ;PUSH Bytes
SHP[rp2]        1          ;SHift Point using reference point
                           #--- PUSHB_2   12 12     ;PUSH Bytes
MIRP[min,black] ecstemw 12 ;Move Indirect Relative Point
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp2]        0          ;SHift Point using reference point
                           #--- PUSHB_1   12        ;PUSH Bytes
SRP0            12         ;Set Reference Point 0
                           #--- PUSHB_5   8 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 8 ;CALL function
                           #--- PUSHB_1   8         ;PUSH Bytes
MDAP[rnd]       8          ;Move Direct Absolute Point
                           #--- PUSHB_2   16 1      ;PUSH Bytes
CALL            1 16       ;CALL function
                           #--- PUSHB_2   12 8      ;PUSH Bytes
SRP1            8          ;Set Reference Point 1
SRP2            12         ;Set Reference Point 2
                           #--- PUSHB_1   4         ;PUSH Bytes
IP              4          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'seven': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   7 1 0     ;PUSH Bytes
CALL            0 1 7      ;CALL function
                           #--- PUSHB_3   1 5 0     ;PUSH Bytes
CALL            0 5 1      ;CALL function
                           #--- PUSHB_2   0 9       ;PUSH Bytes
MIRP[min,black] estemt 0   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   11        ;PUSH Bytes
#MDAP[rnd]       11         ;Move Direct Absolute Point
#                           #--- PUSHB_1   7         ;PUSH Bytes
#MDRP[rp0,rnd,white] 7          ;Move Direct Relative Point
#                           #--- PUSHB_2   6 12      ;PUSH Bytes
#MIRP[min,black] ecstemw 6  ;Move Indirect Relative Point
#                           #--- PUSHB_3   6 7 10    ;PUSH Bytes
#CALL            10 7 6     ;CALL function
#                           #--- PUSHB_4   64 6 3 9  ;PUSH Bytes
#CALL            9 3 6 64   ;CALL function
#                           #--- PUSHB_3   7 6 10    ;PUSH Bytes
#CALL            10 6 7     ;CALL function
#                           #--- PUSHB_4   64 7 0 9  ;PUSH Bytes
#CALL            9 0 7 64   ;CALL function
#                           #--- PUSHB_2   12 1      ;PUSH Bytes
#CALL            1 12       ;CALL function
###u_x2(11, 7,'estemw',6, 10,'estemw',3, 12)
mdap[rnd]   12
mdrp[rp0,min,white] 3
mirp[rp0,min,white] estemw 10
mdap[rnd]   10
mirp[min,black]     estemw 3
srp1    11
srp2    10
ip  7
mdap[rnd]   7
mirp[min,black] estemw 6
srp1    3
srp2    11
ip  0
mdap[rnd]   0
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   0 7       ;PUSH Bytes
SRP1            7          ;Set Reference Point 1
SRP2            0          ;Set Reference Point 2
                           #--- PUSHB_1   3         ;PUSH Bytes
IP              3          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'six': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   16 1 0    ;PUSH Bytes
CALL            0 1 16     ;CALL function
                           #--- PUSHB_2   28 6      ;PUSH Bytes
MIRP[min,black] estemtc 28 ;Move Indirect Relative Point
                           #--- PUSHB_3   22 5 0    ;PUSH Bytes
CALL            0 5 22     ;CALL function
                           #--- PUSHB_2   4 6       ;PUSH Bytes
MIRP[min,black] estemtc 4  ;Move Indirect Relative Point
                           #--- PUSHB_3   4 22 10   ;PUSH Bytes
CALL            10 22 4    ;CALL function
                           #--- PUSHB_4   64 4 1 9  ;PUSH Bytes
CALL            9 1 4 64   ;CALL function
                           #--- PUSHB_5   10 34 16 22 13 ;PUSH Bytes
CALL            13 22 16 34 10 ;CALL function
                           #--- PUSHB_2   10 6      ;PUSH Bytes
MIRP[min,black] estemtc 10 ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   37        ;PUSH Bytes
#MDAP[rnd]       37         ;Move Direct Absolute Point
#                           #--- PUSHB_1   19        ;PUSH Bytes
#MDRP[rp0,rnd,white] 19         ;Move Direct Relative Point
#                           #--- PUSHB_2   25 12     ;PUSH Bytes
#MIRP[min,black] ecstemw 25 ;Move Indirect Relative Point
#                           #--- PUSHB_2   7 10      ;PUSH Bytes
#MIRP[min,black] estemw 7   ;Move Indirect Relative Point
#                           #--- PUSHB_1   25        ;PUSH Bytes
#SRP0            25         ;Set Reference Point 0
#                           #--- PUSHB_2   31 1      ;PUSH Bytes
#CALL            1 31       ;CALL function
#                           #--- PUSHB_2   13 10     ;PUSH Bytes
#MIRP[min,black] estemw 13  ;Move Indirect Relative Point
#                           #--- PUSHB_2   38 1      ;PUSH Bytes
#CALL            1 38       ;CALL function
#                           #--- PUSHB_2   25 7      ;PUSH Bytes
#SRP1            7          ;Set Reference Point 1
#SRP2            25         ;Set Reference Point 2
#                           #--- PUSHB_1   6         ;PUSH Bytes
#IP              6          ;Interpolate Point
#                           #--- PUSHB_1   31        ;PUSH Bytes
#SRP1            31         ;Set Reference Point 1
#                           #--- PUSHB_4   1 4 22 16 ;PUSH Bytes
#                           #--- DEPTH     #4        ;DEPTH of the stack
#SLOOP           4          ;Set LOOP variable
#IP              16 22 4 1  ;Interpolate Point
#                           #--- PUSHB_1   13        ;PUSH Bytes
#SRP2            13         ;Set Reference Point 2
#                           #--- PUSHB_2   24 0      ;PUSH Bytes
#IP              0          ;Interpolate Point
#IP              24         ;Interpolate Point
u_x2(37, 19,'estemwc',7, 31,'estemwc',13, 38)
srp0    7
mdrp[grey]  25
srp0    31
mdrp[rp0,rnd,grey]  1
mirp[min,black] estemw 0
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   34 28     ;PUSH Bytes
SRP1            28         ;Set Reference Point 1
SRP2            34         ;Set Reference Point 2
                           #--- PUSHB_2   19 13     ;PUSH Bytes
IP              13         ;Interpolate Point
IP              19         ;Interpolate Point
                           #--- PUSHB_1   10        ;PUSH Bytes
SRP1            10         ;Set Reference Point 1
                           #--- PUSHB_1   7         ;PUSH Bytes
IP              7          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'slash': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_3   2 5 0     ;PUSH Bytes
CALL            0 5 2      ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   4         ;PUSH Bytes
MDAP[rnd]       4          ;Move Direct Absolute Point
                           #--- PUSHB_2   5 1       ;PUSH Bytes
CALL            1 5        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'sterling': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_5   32 8 0 36 4 ;PUSH Bytes
CALL            4 36 0 8 32 ;CALL function
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_2   2 9       ;PUSH Bytes
MIRP[min,black] estemt 2   ;Move Indirect Relative Point
                           #--- PUSHB_3   15 5 0    ;PUSH Bytes
CALL            0 5 15     ;CALL function
                           #--- PUSHB_2   16 9      ;PUSH Bytes
MIRP[min,black] estemt 16  ;Move Indirect Relative Point
                           #--- PUSHB_1   12        ;PUSH Bytes
DUP             12         ;DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
SRP1            &_DUP_2    ;Set Reference Point 1
                           #--- PUSHB_5   20 8 0 49 4 ;PUSH Bytes
CALL            4 49 0 8 20 ;CALL function
                           #--- PUSHB_5   6 7 1 15 13 ;PUSH Bytes
CALL            13 15 1 7 6 ;CALL function
                           #--- PUSHB_1   24        ;PUSH Bytes
SHP[rp1]        24         ;SHift Point using reference point
                           #--- PUSHB_2   6 8       ;PUSH Bytes
MIRP[min,black] cvt_8 6    ;Move Indirect Relative Point
                           #--- PUSHB_1   26        ;PUSH Bytes
SHP[rp2]        26         ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   34        ;PUSH Bytes
MDAP[rnd]       34         ;Move Direct Absolute Point
                           #--- PUSHB_1   5         ;PUSH Bytes
MDRP[rp0,rnd,white] 5          ;Move Direct Relative Point
                           #--- PUSHB_1   8         ;PUSH Bytes
SHP[rp2]        8          ;SHift Point using reference point
                           #--- PUSHB_5   28 10 0 30 4 ;PUSH Bytes
CALL            4 30 0 10 28 ;CALL function
                           #--- PUSHB_1   23        ;PUSH Bytes
SHP[rp2]        23         ;SHift Point using reference point
                           #--- PUSHB_3   28 5 10   ;PUSH Bytes
CALL            10 5 28    ;CALL function
                           #--- PUSHB_4   64 28 0 9 ;PUSH Bytes
CALL            9 0 28 64  ;CALL function
                           #--- PUSHB_4   64 28 26 9 ;PUSH Bytes
CALL            9 26 28 64 ;CALL function
                           #--- PUSHB_3   5 28 10   ;PUSH Bytes
CALL            10 28 5    ;CALL function
                           #--- PUSHB_4   64 5 1 9  ;PUSH Bytes
CALL            9 1 5 64   ;CALL function
                           #--- PUSHB_4   64 5 6 9  ;PUSH Bytes
CALL            9 6 5 64   ;CALL function
                           #--- PUSHB_2   35 1      ;PUSH Bytes
CALL            1 35       ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   2 32      ;PUSH Bytes
SRP1            32         ;Set Reference Point 1
SRP2            2          ;Set Reference Point 2
                           #--- PUSHB_1   31        ;PUSH Bytes
IP              31         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    't': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   3 1 0     ;PUSH Bytes
CALL            0 1 3      ;CALL function
                           #--- PUSHB_2   20 6      ;PUSH Bytes
MIRP[min,black] estemtc 20 ;Move Indirect Relative Point
                           #--- PUSHB_1   8         ;PUSH Bytes
MDAP[rnd]       8          ;Move Direct Absolute Point
                           #--- PUSHB_1   15        ;PUSH Bytes
SHP[rp1]        15         ;SHift Point using reference point
                           #--- PUSHB_2   9 9       ;PUSH Bytes
MIRP[min,black] estemt 9   ;Move Indirect Relative Point
                           #--- PUSHB_1   13        ;PUSH Bytes
SHP[rp2]        13         ;SHift Point using reference point
                           #--- PUSHB_3   9 8 10    ;PUSH Bytes
CALL            10 8 9     ;CALL function
                           #--- PUSHB_4   64 9 11 9 ;PUSH Bytes
CALL            9 11 9 64  ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   22        ;PUSH Bytes
#MDAP[rnd]       22         ;Move Direct Absolute Point
#                           #--- PUSHB_1   6         ;PUSH Bytes
#MDRP[rp0,rnd,white] 6          ;Move Direct Relative Point
#                           #--- PUSHB_1   10        ;PUSH Bytes
#SHP[rp2]        10         ;SHift Point using reference point
#                           #--- PUSHB_2   17 10     ;PUSH Bytes
#MIRP[min,black] estemw 17  ;Move Indirect Relative Point
#                           #--- PUSHB_1   12        ;PUSH Bytes
#SHP[rp2]        12         ;SHift Point using reference point
#                           #--- PUSHB_3   17 6 10   ;PUSH Bytes
#CALL            10 6 17    ;CALL function
#                           #--- PUSHB_4   64 17 15 9 ;PUSH Bytes
#CALL            9 15 17 64 ;CALL function
#                           #--- PUSHB_3   6 17 10   ;PUSH Bytes
#CALL            10 17 6    ;CALL function
#                           #--- PUSHB_4   64 6 8 9  ;PUSH Bytes
#CALL            9 8 6 64   ;CALL function
#                           #--- PUSHB_2   23 1      ;PUSH Bytes
#CALL            1 23       ;CALL function
u_x1(22, (6,10),'estemw',(17,13), 23)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   20 3      ;PUSH Bytes
SRP1            3          ;Set Reference Point 1
SRP2            20         ;Set Reference Point 2
                           #--- PUSHB_1   1         ;PUSH Bytes
IP              1          ;Interpolate Point
                           #--- PUSHB_1   8         ;PUSH Bytes
SRP1            8          ;Set Reference Point 1
                           #--- PUSHB_1   0         ;PUSH Bytes
IP              0          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'three': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_2   7 6       ;PUSH Bytes
MIRP[min,black] estemtc 7  ;Move Indirect Relative Point
                           #--- PUSHB_3   7 0 10    ;PUSH Bytes
CALL            10 0 7     ;CALL function
                           #--- PUSHB_4   64 7 3 9  ;PUSH Bytes
CALL            9 3 7 64   ;CALL function
                           #--- PUSHB_3   31 5 0    ;PUSH Bytes
CALL            0 5 31     ;CALL function
                           #--- PUSHB_2   24 6      ;PUSH Bytes
MIRP[min,black] estemtc 24 ;Move Indirect Relative Point
                           #--- PUSHB_5   18 13 0 31 13 ;PUSH Bytes
CALL            13 31 0 13 18 ;CALL function
                           #--- PUSHB_2   18 9      ;PUSH Bytes
MIRP[min,black] estemt 18  ;Move Indirect Relative Point
                           #--- PUSHB_4   28 0 31 8 ;PUSH Bytes
CALL            8 31 0 28  ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   43        ;PUSH Bytes
#MDAP[rnd]       43         ;Move Direct Absolute Point
#                           #--- PUSHB_1   3         ;PUSH Bytes
#MDRP[rp0,rnd,white] 3          ;Move Direct Relative Point
#                           #--- PUSHB_2   4 10      ;PUSH Bytes
#MIRP[min,black] estemw 4   ;Move Indirect Relative Point
#                           #--- PUSHB_1   4         ;PUSH Bytes
#SRP0            4          ;Set Reference Point 0
#                           #--- PUSHB_1   27        ;PUSH Bytes
#DUP             27         ;DUPlicate top stack element
#MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
#SRP1            &_DUP_2    ;Set Reference Point 1
#                           #--- PUSHB_2   28 10     ;PUSH Bytes
#MIRP[min,black] estemw 28  ;Move Indirect Relative Point
#                           #--- PUSHB_1   28        ;PUSH Bytes
#MDAP[rnd]       28         ;Move Direct Absolute Point
#                           #--- PUSHB_2   27 10     ;PUSH Bytes
#MIRP[min,black] estemw 27  ;Move Indirect Relative Point
#                           #--- PUSHB_1   4         ;PUSH Bytes
#SRP0            4          ;Set Reference Point 0
#                           #--- PUSHB_2   10 1      ;PUSH Bytes
#CALL            1 10       ;CALL function
#                           #--- PUSHB_2   40 10     ;PUSH Bytes
#MIRP[min,black] estemw 40  ;Move Indirect Relative Point
#                           #--- PUSHB_1   21        ;PUSH Bytes
#DUP             21         ;DUPlicate top stack element
#MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
#SRP1            &_DUP_2    ;Set Reference Point 1
#                           #--- PUSHB_2   34 10     ;PUSH Bytes
#MIRP[min,black] estemw 34  ;Move Indirect Relative Point
#                           #--- PUSHB_2   44 1      ;PUSH Bytes
#CALL            1 44       ;CALL function
#                           #--- PUSHB_2   21 27     ;PUSH Bytes
#SRP1            27         ;Set Reference Point 1
#SRP2            21         ;Set Reference Point 2
#                           #--- PUSHB_5   7 0 13 15 31 ;PUSH Bytes
#                           #--- DEPTH     #5        ;DEPTH of the stack
#SLOOP           5          ;Set LOOP variable
#IP              31 15 13 0 7 ;Interpolate Point
#                           #--- PUSHB_2   34 10     ;PUSH Bytes
#SRP1            10         ;Set Reference Point 1
#SRP2            34         ;Set Reference Point 2
#                           #--- PUSHB_1   37        ;PUSH Bytes
#IP              37         ;Interpolate Point
u_x2(43, 3,'estemw',4, 10,'estemwc',40, 44)
srp0    3
mdrp[rnd,grey]  15
mdrp[rp0,rnd,grey]  28
mirp[min,black] estemw 27
srp0    10
mdrp[rp0,rnd,grey]  21
mirp[min,black] estemw 34
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   13 7      ;PUSH Bytes
SRP1            7          ;Set Reference Point 1
SRP2            13         ;Set Reference Point 2
                           #--- PUSHB_2   15 40     ;PUSH Bytes
IP              40         ;Interpolate Point
IP              15         ;Interpolate Point
                           #--- PUSHB_1   18        ;PUSH Bytes
SRP1            18         ;Set Reference Point 1
                           #--- PUSHB_1   37        ;PUSH Bytes
IP              37         ;Interpolate Point
                           #--- PUSHB_2   24 28     ;PUSH Bytes
SRP1            28         ;Set Reference Point 1
SRP2            24         ;Set Reference Point 2
                           #--- PUSHB_2   21 34     ;PUSH Bytes
IP              34         ;Interpolate Point
IP              21         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'two': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_2   24 9      ;PUSH Bytes
MIRP[min,black] estemt 24  ;Move Indirect Relative Point
                           #--- PUSHB_3   16 5 0    ;PUSH Bytes
CALL            0 5 16     ;CALL function
                           #--- PUSHB_2   9 9       ;PUSH Bytes
MIRP[min,black] estemt 9   ;Move Indirect Relative Point
                           #--- PUSHB_3   9 16 10   ;PUSH Bytes
CALL            10 16 9    ;CALL function
                           #--- PUSHB_4   64 9 13 9 ;PUSH Bytes
CALL            9 13 9 64  ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   26        ;PUSH Bytes
#MDAP[rnd]       26         ;Move Direct Absolute Point
#                           #--- PUSHB_1   13        ;PUSH Bytes
#MDRP[rp0,rnd,white] 13         ;Move Direct Relative Point
#                           #--- PUSHB_2   12 10     ;PUSH Bytes
#MIRP[min,black] estemw 12  ;Move Indirect Relative Point
#                           #--- PUSHB_1   12        ;PUSH Bytes
#SRP0            12         ;Set Reference Point 0
#                           #--- PUSHB_2   6 1       ;PUSH Bytes
#CALL            1 6        ;CALL function
#                           #--- PUSHB_2   19 10     ;PUSH Bytes
#MIRP[min,black] estemw 19  ;Move Indirect Relative Point
#                           #--- PUSHB_1   0         ;PUSH Bytes
#SHP[rp2]        0          ;SHift Point using reference point
#                           #--- PUSHB_3   6 19 10   ;PUSH Bytes
#CALL            10 19 6    ;CALL function
#                           #--- PUSHB_4   64 6 1 9  ;PUSH Bytes
#CALL            9 1 6 64   ;CALL function
#                           #--- PUSHB_2   27 1      ;PUSH Bytes
#CALL            1 27       ;CALL function
#                           #--- PUSHB_2   6 12      ;PUSH Bytes
#SRP1            12         ;Set Reference Point 1
#SRP2            6          ;Set Reference Point 2
#                           #--- PUSHB_4   3 16 21 24 ;PUSH Bytes
#                           #--- DEPTH     #4        ;DEPTH of the stack
#SLOOP           4          ;Set LOOP variable
#IP              24 21 16 3 ;Interpolate Point
u_x2(26, 1,'ecstemwc',24, 6,'estemw',19, 27)
srp0    1
mdrp[rp0,rnd,grey]  13
mirp[min,black] estemw 12
srp0    19
mdrp[grey]  25
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   9 24      ;PUSH Bytes
SRP1            24         ;Set Reference Point 1
SRP2            9          ;Set Reference Point 2
                           #--- PUSHB_2   3 19      ;PUSH Bytes
IP              19         ;Interpolate Point
IP              3          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'u': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   2 1 0     ;PUSH Bytes
CALL            0 1 2      ;CALL function
                           #--- PUSHB_3   6 1 0     ;PUSH Bytes
CALL            0 1 6      ;CALL function
                           #--- PUSHB_2   15 6      ;PUSH Bytes
MIRP[min,black] estemtc 15 ;Move Indirect Relative Point
                           #--- PUSHB_3   10 3 0    ;PUSH Bytes
CALL            0 3 10     ;CALL function
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp1]        0          ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   20        ;PUSH Bytes
#MDAP[rnd]       20         ;Move Direct Absolute Point
#                           #--- PUSHB_1   9         ;PUSH Bytes
#MDRP[rp0,rnd,white] 9          ;Move Direct Relative Point
#                           #--- PUSHB_2   12 10     ;PUSH Bytes
#MIRP[min,black] estemw 12  ;Move Indirect Relative Point
#                           #--- PUSHB_1   12        ;PUSH Bytes
#SRP0            12         ;Set Reference Point 0
#                           #--- PUSHB_2   18 1      ;PUSH Bytes
#CALL            1 18       ;CALL function
#                           #--- PUSHB_1   2         ;PUSH Bytes
#SHP[rp2]        2          ;SHift Point using reference point
#                           #--- PUSHB_2   1 10      ;PUSH Bytes
#MIRP[min,black] estemw 1   ;Move Indirect Relative Point
#                           #--- PUSHB_2   21 1      ;PUSH Bytes
#CALL            1 21       ;CALL function
#                           #--- PUSHB_2   18 12     ;PUSH Bytes
#SRP1            12         ;Set Reference Point 1
#SRP2            18         ;Set Reference Point 2
#                           #--- PUSHB_1   6         ;PUSH Bytes
#IP              6          ;Interpolate Point
u_x2(20, 10,'estemw',11, (19,3),'estemw',1, 21)
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   15 2      ;PUSH Bytes
SRP1            2          ;Set Reference Point 1
SRP2            15         ;Set Reference Point 2
                           #--- PUSHB_1   3         ;PUSH Bytes
IP              3          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'underscoredbl': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   5 0 0     ;PUSH Bytes
CALL            0 0 5      ;CALL function
                           #--- PUSHB_2   6 7       ;PUSH Bytes
MIRP[min,black] cvt_7 6    ;Move Indirect Relative Point
                           #--- PUSHB_1   1         ;PUSH Bytes
MDAP[rnd]       1          ;Move Direct Absolute Point
                           #--- PUSHB_2   2 7       ;PUSH Bytes
MIRP[min,black] cvt_7 2    ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   8         ;PUSH Bytes
MDAP[rnd]       8          ;Move Direct Absolute Point
                           #--- PUSHB_2   9 1       ;PUSH Bytes
CALL            1 9        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni00A0': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   5 1 0     ;PUSH Bytes
CALL            0 1 5      ;CALL function
                           #--- PUSHB_3   6 3 0     ;PUSH Bytes
CALL            0 3 6      ;CALL function
                           #--- PUSHB_1   1         ;PUSH Bytes
MDAP[rnd]       1          ;Move Direct Absolute Point
                           #--- PUSHB_2   2 9       ;PUSH Bytes
MIRP[min,black] estemt 2   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   8         ;PUSH Bytes
MDAP[rnd]       8          ;Move Direct Absolute Point
                           #--- PUSHB_1   6         ;PUSH Bytes
MDRP[rp0,rnd,white] 6          ;Move Direct Relative Point
                           #--- PUSHB_5   7 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 7 ;CALL function
                           #--- PUSHB_4   22 6 1 14 ;PUSH Bytes
CALL            14 1 6 22  ;CALL function
                           #--- PUSHB_1   5         ;PUSH Bytes
SHP[rp1]        5          ;SHift Point using reference point
                           #--- PUSHB_5   0 10 0 30 4 ;PUSH Bytes
CALL            4 30 0 10 0 ;CALL function
                           #--- PUSHB_1   4         ;PUSH Bytes
SHP[rp2]        4          ;SHift Point using reference point
                           #--- PUSHB_2   9 1       ;PUSH Bytes
CALL            1 9        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni00AD': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   0         ;PUSH Bytes
MDAP[rnd]       0          ;Move Direct Absolute Point
                           #--- PUSHB_5   12 7 0 56 4 ;PUSH Bytes
CALL            4 56 0 7 12 ;CALL function
                           #--- PUSHB_1   27        ;PUSH Bytes
MDAP[rnd]       27         ;Move Direct Absolute Point
                           #--- PUSHB_2   46 7      ;PUSH Bytes
MIRP[min,black] cvt_7 46   ;Move Indirect Relative Point
                           #--- PUSHB_3   27 46 10  ;PUSH Bytes
CALL            10 46 27   ;CALL function
                           #--- PUSHB_4   64 27 29 9 ;PUSH Bytes
CALL            9 29 27 64 ;CALL function
                           #--- PUSHB_1   24        ;PUSH Bytes
SHP[rp2]        24         ;SHift Point using reference point
                           #--- PUSHB_1   45        ;PUSH Bytes
MDAP[rnd]       45         ;Move Direct Absolute Point
                           #--- PUSHB_2   31 7      ;PUSH Bytes
MIRP[min,black] cvt_7 31   ;Move Indirect Relative Point
                           #--- PUSHB_1   18        ;PUSH Bytes
MDAP[rnd]       18         ;Move Direct Absolute Point
                           #--- PUSHB_5   6 7 0 56 4 ;PUSH Bytes
CALL            4 56 0 7 6 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   47        ;PUSH Bytes
MDAP[rnd]       47         ;Move Direct Absolute Point
                           #--- PUSHB_1   3         ;PUSH Bytes
MDRP[rp0,rnd,white] 3          ;Move Direct Relative Point
                           #--- PUSHB_5   21 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 21 ;CALL function
                           #--- PUSHB_1   21        ;PUSH Bytes
SRP0            21         ;Set Reference Point 0
                           #--- PUSHB_2   29 1      ;PUSH Bytes
CALL            1 29       ;CALL function
                           #--- PUSHB_5   28 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 28 ;CALL function
                           #--- PUSHB_1   45        ;PUSH Bytes
SHP[rp2]        45         ;SHift Point using reference point
                           #--- PUSHB_1   28        ;PUSH Bytes
SRP0            28         ;Set Reference Point 0
                           #--- PUSHB_2   41 1      ;PUSH Bytes
CALL            1 41       ;CALL function
                           #--- PUSHB_5   34 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 34 ;CALL function
                           #--- PUSHB_1   34        ;PUSH Bytes
SRP0            34         ;Set Reference Point 0
                           #--- PUSHB_2   15 1      ;PUSH Bytes
CALL            1 15       ;CALL function
                           #--- PUSHB_5   9 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 9 ;CALL function
                           #--- PUSHB_2   48 1      ;PUSH Bytes
CALL            1 48       ;CALL function
                           #--- PUSHB_2   41 28     ;PUSH Bytes
SRP1            28         ;Set Reference Point 1
SRP2            41         ;Set Reference Point 2
                           #--- PUSHB_6   6 0 18 26 12 37 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              37 12 26 18 0 6 ;Interpolate Point
                           #--- PUSHB_1   34        ;PUSH Bytes
SRP1            34         ;Set Reference Point 1
                           #--- PUSHB_1   25        ;PUSH Bytes
IP              25         ;Interpolate Point
                           #--- PUSHB_1   15        ;PUSH Bytes
SRP2            15         ;Set Reference Point 2
                           #--- PUSHB_1   24        ;PUSH Bytes
IP              24         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   46 27     ;PUSH Bytes
SRP1            27         ;Set Reference Point 1
SRP2            46         ;Set Reference Point 2
                           #--- PUSHB_5   9 15 21 3 37 ;PUSH Bytes
                           #--- DEPTH     #5        ;DEPTH of the stack
SLOOP           5          ;Set LOOP variable
IP              37 3 21 15 9 ;Interpolate Point
                           #--- PUSHB_1   45        ;PUSH Bytes
SRP1            45         ;Set Reference Point 1
                           #--- PUSHB_1   34        ;PUSH Bytes
IP              34         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni00B2': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   16 5 0    ;PUSH Bytes
CALL            0 5 16     ;CALL function
                           #--- PUSHB_5   15 9 0 33 4 ;PUSH Bytes
CALL            4 33 0 9 15 ;CALL function
                           #--- PUSHB_1   19        ;PUSH Bytes
DUP             19         ;DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
SRP1            &_DUP_2    ;Set Reference Point 1
                           #--- PUSHB_2   11 8      ;PUSH Bytes
MIRP[min,black] cvt_8 11   ;Move Indirect Relative Point
                           #--- PUSHB_1   1         ;PUSH Bytes
MDAP[rnd]       1          ;Move Direct Absolute Point
                           #--- PUSHB_2   27 8      ;PUSH Bytes
MIRP[min,black] cvt_8 27   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   29        ;PUSH Bytes
MDAP[rnd]       29         ;Move Direct Absolute Point
                           #--- PUSHB_1   8         ;PUSH Bytes
MDRP[rp0,rnd,white] 8          ;Move Direct Relative Point
                           #--- PUSHB_5   22 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 22 ;CALL function
                           #--- PUSHB_3   22 8 10   ;PUSH Bytes
CALL            10 8 22    ;CALL function
                           #--- PUSHB_4   64 22 0 9 ;PUSH Bytes
CALL            9 0 22 64  ;CALL function
                           #--- PUSHB_3   8 22 10   ;PUSH Bytes
CALL            10 22 8    ;CALL function
                           #--- PUSHB_4   64 8 1 9  ;PUSH Bytes
CALL            9 1 8 64   ;CALL function
                           #--- PUSHB_1   15        ;PUSH Bytes
SHP[rp2]        15         ;SHift Point using reference point
                           #--- PUSHB_2   30 1      ;PUSH Bytes
CALL            1 30       ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   15 27     ;PUSH Bytes
SRP1            27         ;Set Reference Point 1
SRP2            15         ;Set Reference Point 2
                           #--- PUSHB_3   8 2 22    ;PUSH Bytes
IP              22         ;Interpolate Point
IP              2          ;Interpolate Point
IP              8          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni00B3': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   0         ;PUSH Bytes
MDAP[rnd]       0          ;Move Direct Absolute Point
                           #--- PUSHB_2   8 8       ;PUSH Bytes
MIRP[min,black] cvt_8 8    ;Move Indirect Relative Point
                           #--- PUSHB_1   3         ;PUSH Bytes
DUP             3          ;DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
SRP1            &_DUP_2    ;Set Reference Point 1
                           #--- PUSHB_5   4 9 0 33 4 ;PUSH Bytes
CALL            4 33 0 9 4 ;CALL function
                           #--- PUSHB_1   15        ;PUSH Bytes
MDAP[rnd]       15         ;Move Direct Absolute Point
                           #--- PUSHB_2   16 8      ;PUSH Bytes
MIRP[min,black] cvt_8 16   ;Move Indirect Relative Point
                           #--- PUSHB_1   23        ;PUSH Bytes
MDAP[rnd]       23         ;Move Direct Absolute Point
                           #--- PUSHB_2   31 8      ;PUSH Bytes
MIRP[min,black] cvt_8 31   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   44        ;PUSH Bytes
MDAP[rnd]       44         ;Move Direct Absolute Point
                           #--- PUSHB_1   11        ;PUSH Bytes
MDRP[rp0,rnd,white] 11         ;Move Direct Relative Point
                           #--- PUSHB_5   41 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 41 ;CALL function
                           #--- PUSHB_1   41        ;PUSH Bytes
SRP0            41         ;Set Reference Point 0
                           #--- PUSHB_1   34        ;PUSH Bytes
DUP             34         ;DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
SRP1            &_DUP_2    ;Set Reference Point 1
                           #--- PUSHB_5   20 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 20 ;CALL function
                           #--- PUSHB_1   20        ;PUSH Bytes
MDAP[rnd]       20         ;Move Direct Absolute Point
                           #--- PUSHB_5   34 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 34 ;CALL function
                           #--- PUSHB_2   45 1      ;PUSH Bytes
CALL            1 45       ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   15 4      ;PUSH Bytes
SRP1            4          ;Set Reference Point 1
SRP2            15         ;Set Reference Point 2
                           #--- PUSHB_2   11 41     ;PUSH Bytes
IP              41         ;Interpolate Point
IP              11         ;Interpolate Point
                           #--- PUSHB_1   16        ;PUSH Bytes
SRP1            16         ;Set Reference Point 1
                           #--- PUSHB_2   37 38     ;PUSH Bytes
IP              38         ;Interpolate Point
IP              37         ;Interpolate Point
                           #--- PUSHB_1   23        ;PUSH Bytes
SRP2            23         ;Set Reference Point 2
                           #--- PUSHB_3   26 27 34  ;PUSH Bytes
IP              34         ;Interpolate Point
IP              27         ;Interpolate Point
IP              26         ;Interpolate Point
                           #--- PUSHB_1   31        ;PUSH Bytes
SRP1            31         ;Set Reference Point 1
                           #--- PUSHB_1   28        ;PUSH Bytes
IP              28         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E01': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   14 1 0    ;PUSH Bytes
CALL            0 1 14     ;CALL function
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_3   21 4 0    ;PUSH Bytes
CALL            0 4 21     ;CALL function
                           #--- PUSHB_2   5 6       ;PUSH Bytes
MIRP[min,black] estemtc 5  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   25        ;PUSH Bytes
#MDAP[rnd]       25         ;Move Direct Absolute Point
#                           #--- PUSHB_1   14        ;PUSH Bytes
#MDRP[rp0,rnd,white] 14         ;Move Direct Relative Point
#                           #--- PUSHB_2   13 10     ;PUSH Bytes
#MIRP[min,black] estemw 13  ;Move Indirect Relative Point
#                           #--- PUSHB_1   13        ;PUSH Bytes
#SRP0            13         ;Set Reference Point 0
#                           #--- PUSHB_2   1 1       ;PUSH Bytes
#CALL            1 1        ;CALL function
#                           #--- PUSHB_2   0 10      ;PUSH Bytes
#MIRP[min,black] estemw 0   ;Move Indirect Relative Point
#                           #--- PUSHB_2   26 1      ;PUSH Bytes
#CALL            1 26       ;CALL function
#                           #--- PUSHB_2   13 14     ;PUSH Bytes
#SRP1            14         ;Set Reference Point 1
#SRP2            13         ;Set Reference Point 2
#                           #--- PUSHB_2   8 17      ;PUSH Bytes
#IP              17         ;Interpolate Point
#IP              8          ;Interpolate Point
#                           #--- PUSHB_1   1         ;PUSH Bytes
#SRP1            1          ;Set Reference Point 1
#                           #--- PUSHB_3   5 9 21    ;PUSH Bytes
#IP              21         ;Interpolate Point
#IP              9          ;Interpolate Point
#IP              5          ;Interpolate Point
u_x2(25, 14,'tstemw',13, 1,'tstemw',0, 26)
srp1    25
srp2    14
ip  18
srp0    18
mdrp[grey]  17
mirp[rp0,min,black] tstemw 8
mdrp[grey]  10
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   5 14      ;PUSH Bytes
SRP1            14         ;Set Reference Point 1
SRP2            5          ;Set Reference Point 2
                           #--- PUSHB_1   18        ;PUSH Bytes
IP              18         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E02': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_2   27 9      ;PUSH Bytes
MIRP[min,black] estemt 27  ;Move Indirect Relative Point
                           #--- PUSHB_3   29 4 0    ;PUSH Bytes
CALL            0 4 29     ;CALL function
                           #--- PUSHB_3   21 4 0    ;PUSH Bytes
CALL            0 4 21     ;CALL function
                           #--- PUSHB_5   7 8 0 36 4 ;PUSH Bytes
CALL            4 36 0 8 7 ;CALL function
                           #--- PUSHB_5   31 15 1 21 13 ;PUSH Bytes
CALL            13 21 1 15 31 ;CALL function
                           #--- PUSHB_2   31 8      ;PUSH Bytes
MIRP[min,black] cvt_8 31   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   43        ;PUSH Bytes
#MDAP[rnd]       43         ;Move Direct Absolute Point
#                           #--- PUSHB_1   18        ;PUSH Bytes
#MDRP[rp0,rnd,white] 18         ;Move Direct Relative Point
#                           #--- PUSHB_5   40 10 0 22 4 ;PUSH Bytes
#CALL            4 22 0 10 40 ;CALL function
#                           #--- PUSHB_1   40        ;PUSH Bytes
#SRP0            40         ;Set Reference Point 0
#                           #--- PUSHB_2   2 1       ;PUSH Bytes
#CALL            1 2        ;CALL function
#                           #--- PUSHB_2   27 10     ;PUSH Bytes
#MIRP[min,black] estemw 27  ;Move Indirect Relative Point
#                           #--- PUSHB_4   12 27 2 8 ;PUSH Bytes
#CALL            8 2 27 12  ;CALL function
#                           #--- PUSHB_5   34 10 0 13 4 ;PUSH Bytes
#CALL            4 13 0 10 34 ;CALL function
#                           #--- PUSHB_1   34        ;PUSH Bytes
#MDAP[rnd]       34         ;Move Direct Absolute Point
#                           #--- PUSHB_5   12 10 0 13 4 ;PUSH Bytes
#CALL            4 13 0 10 12 ;CALL function
#                           #--- PUSHB_4   4 27 2 8  ;PUSH Bytes
#CALL            8 2 27 4   ;CALL function
#                           #--- PUSHB_2   24 10     ;PUSH Bytes
#MIRP[min,black] estemw 24  ;Move Indirect Relative Point
#                           #--- PUSHB_1   27        ;PUSH Bytes
#SRP0            27         ;Set Reference Point 0
#                           #--- PUSHB_2   28 1      ;PUSH Bytes
#CALL            1 28       ;CALL function
#                           #--- PUSHB_2   0 10      ;PUSH Bytes
#MIRP[min,black] estemw 0   ;Move Indirect Relative Point
#                           #--- PUSHB_2   44 1      ;PUSH Bytes
#CALL            1 44       ;CALL function
#                           #--- PUSHB_2   34 40     ;PUSH Bytes
#SRP1            40         ;Set Reference Point 1
#SRP2            34         ;Set Reference Point 2
#                           #--- PUSHB_2   15 9      ;PUSH Bytes
#IP              9          ;Interpolate Point
#IP              15         ;Interpolate Point
#                           #--- PUSHB_2   12 2      ;PUSH Bytes
#SRP1            2          ;Set Reference Point 1
#SRP2            12         ;Set Reference Point 2
#                           #--- PUSHB_2   7 21      ;PUSH Bytes
#IP              21         ;Interpolate Point
#IP              7          ;Interpolate Point
u_x2(43, 1,'tstemw',27, 28,'tstemw',0, 44, fshift=0)
mdapr(18)
mirprg('ecstemwc',9)
head1(12,[40,34])
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_2   7 31      ;PUSH Bytes
#SRP1            31         ;Set Reference Point 1
#SRP2            7          ;Set Reference Point 2
#                           #--- PUSHB_5   4 9 18 24 37 ;PUSH Bytes
#                           #--- DEPTH     #5        ;DEPTH of the stack
#SLOOP           5          ;Set LOOP variable
#IP              37 24 18 9 4 ;Interpolate Point
mdapr(15)
xhead0(31,37)
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E03': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_2   34 9      ;PUSH Bytes
MIRP[min,black] estemt 34  ;Move Indirect Relative Point
                           #--- PUSHB_3   36 4 0    ;PUSH Bytes
CALL            0 4 36     ;CALL function
                           #--- PUSHB_2   26 28     ;PUSH Bytes
SHP[rp1]        28         ;SHift Point using reference point
SHP[rp1]        26         ;SHift Point using reference point
                           #--- PUSHB_3   14 2 0    ;PUSH Bytes
CALL            0 2 14     ;CALL function
                           #--- PUSHB_2   44 8      ;PUSH Bytes
MIRP[min,black] cvt_8 44   ;Move Indirect Relative Point
                           #--- PUSHB_5   38 20 1 14 13 ;PUSH Bytes
CALL            13 14 1 20 38 ;CALL function
                           #--- PUSHB_2   38 8      ;PUSH Bytes
MIRP[min,black] cvt_8 38   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   50        ;PUSH Bytes
#MDAP[rnd]       50         ;Move Direct Absolute Point
#                           #--- PUSHB_1   23        ;PUSH Bytes
#MDRP[rp0,rnd,white] 23         ;Move Direct Relative Point
#                           #--- PUSHB_5   47 10 0 22 4 ;PUSH Bytes
#CALL            4 22 0 10 47 ;CALL function
#                           #--- PUSHB_1   47        ;PUSH Bytes
#SRP0            47         ;Set Reference Point 0
#                           #--- PUSHB_2   2 1       ;PUSH Bytes
#CALL            1 2        ;CALL function
#                           #--- PUSHB_2   34 10     ;PUSH Bytes
#MIRP[min,black] estemw 34  ;Move Indirect Relative Point
#                           #--- PUSHB_4   17 34 2 8 ;PUSH Bytes
#CALL            8 2 34 17  ;CALL function
#                           #--- PUSHB_5   41 10 0 13 4 ;PUSH Bytes
#CALL            4 13 0 10 41 ;CALL function
#                           #--- PUSHB_1   41        ;PUSH Bytes
#MDAP[rnd]       41         ;Move Direct Absolute Point
#                           #--- PUSHB_5   17 10 0 13 4 ;PUSH Bytes
#CALL            4 13 0 10 17 ;CALL function
#                           #--- PUSHB_4   4 34 2 8  ;PUSH Bytes
#CALL            8 2 34 4   ;CALL function
#                           #--- PUSHB_2   31 10     ;PUSH Bytes
#MIRP[min,black] estemw 31  ;Move Indirect Relative Point
#                           #--- PUSHB_1   34        ;PUSH Bytes
#SRP0            34         ;Set Reference Point 0
#                           #--- PUSHB_2   35 1      ;PUSH Bytes
#CALL            1 35       ;CALL function
#                           #--- PUSHB_2   0 10      ;PUSH Bytes
#MIRP[min,black] estemw 0   ;Move Indirect Relative Point
#                           #--- PUSHB_2   51 1      ;PUSH Bytes
#CALL            1 51       ;CALL function
#                           #--- PUSHB_2   41 47     ;PUSH Bytes
#SRP1            47         ;Set Reference Point 1
#SRP2            41         ;Set Reference Point 2
#                           #--- PUSHB_5   9 14 20 26 12 ;PUSH Bytes
#                           #--- DEPTH     #5        ;DEPTH of the stack
#SLOOP           5          ;Set LOOP variable
#IP              12 26 20 14 9 ;Interpolate Point
#                           #--- PUSHB_1   2         ;PUSH Bytes
#SRP1            2          ;Set Reference Point 1
#                           #--- PUSHB_2   8 27      ;PUSH Bytes
#IP              27         ;Interpolate Point
#IP              8          ;Interpolate Point
#                           #--- PUSHB_2   4 17      ;PUSH Bytes
#SRP1            17         ;Set Reference Point 1
#SRP2            4          ;Set Reference Point 2
#                           #--- PUSHB_1   7         ;PUSH Bytes
#IP              7          ;Interpolate Point
#                           #--- PUSHB_1   34        ;PUSH Bytes
#SRP1            34         ;Set Reference Point 1
#                           #--- PUSHB_1   28        ;PUSH Bytes
#IP              28         ;Interpolate Point
u_x2(50, 1,'tstemw',34, 35,'tstemw',0, 51, fshift=0)
mdapr(23)
#head1(17,41,47,ds="11-8 12-8 13-8 16-8 20-8 21-8 ")
#head1(17,[47,41])
mirp0rg('headdia',17)
xhead0(41,47,direction='-')
add_ip(23,31,[26,27,28,7,8,9])
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_2   44 38     ;PUSH Bytes
#SRP1            38         ;Set Reference Point 1
#SRP2            44         ;Set Reference Point 2
#                           #--- PUSHB_2   23 17     ;PUSH Bytes
#IP              17         ;Interpolate Point
#IP              23         ;Interpolate Point
#                           #--- PUSHB_1   14        ;PUSH Bytes
#SRP1            14         ;Set Reference Point 1
#                           #--- PUSHB_4   4 12 8 31 ;PUSH Bytes
#                           #--- DEPTH     #4        ;DEPTH of the stack
#SLOOP           4          ;Set LOOP variable
#IP              31 8 12 4  ;Interpolate Point
#                           #--- PUSHB_1   36        ;PUSH Bytes
#SRP2            36         ;Set Reference Point 2
#                           #--- PUSHB_3   9 7 27    ;PUSH Bytes
#IP              27         ;Interpolate Point
#IP              7          ;Interpolate Point
#IP              9          ;Interpolate Point
srp0(14)
head2(20,[38,44])
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E04': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   29 1 0    ;PUSH Bytes
CALL            0 1 29     ;CALL function
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_3   38 4 0    ;PUSH Bytes
CALL            0 4 38     ;CALL function
                           #--- PUSHB_2   5 6       ;PUSH Bytes
MIRP[min,black] estemtc 5  ;Move Indirect Relative Point
                           #--- PUSHB_5   23 42 29 38 13 ;PUSH Bytes
#CALL            13 38 29 42 23 ;CALL function
#                           #--- PUSHB_2   23 8      ;PUSH Bytes
#MIRP[min,black] cvt_8 23   ;Move Indirect Relative Point
#                           #--- PUSHB_5   17 48 29 38 13 ;PUSH Bytes
#CALL            13 38 29 48 17 ;CALL function
#                           #--- PUSHB_2   17 8      ;PUSH Bytes
#MIRP[min,black] cvt_8 17   ;Move Indirect Relative Point
srp0    5
mdrp0mrw(17)
shpix -16 17
mdapr(17)
head2(23,[42,48])
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
#                           #--- PUSHB_1   54        ;PUSH Bytes
#MDAP[rnd]       54         ;Move Direct Absolute Point
#                           #--- PUSHB_1   35        ;PUSH Bytes
#MDRP[rp0,rnd,white] 35         ;Move Direct Relative Point
#                           #--- PUSHB_2   8 10      ;PUSH Bytes
#MIRP[min,black] estemw 8   ;Move Indirect Relative Point
#                           #--- PUSHB_1   8         ;PUSH Bytes
#SRP0            8          ;Set Reference Point 0
#                           #--- PUSHB_2   45 1      ;PUSH Bytes
#CALL            1 45       ;CALL function
#                           #--- PUSHB_5   20 10 0 13 4 ;PUSH Bytes
#CALL            4 13 0 10 20 ;CALL function
#                           #--- PUSHB_1   20        ;PUSH Bytes
#SRP0            20         ;Set Reference Point 0
#                           #--- PUSHB_2   1 1       ;PUSH Bytes
#CALL            1 1        ;CALL function
#                           #--- PUSHB_2   0 10      ;PUSH Bytes
#MIRP[min,black] estemw 0   ;Move Indirect Relative Point
#                           #--- PUSHB_2   55 1      ;PUSH Bytes
#CALL            1 55       ;CALL function
#                           #--- PUSHB_2   8 35      ;PUSH Bytes
#SRP1            35         ;Set Reference Point 1
#SRP2            8          ;Set Reference Point 2
#                           #--- PUSHB_1   29        ;PUSH Bytes
#IP              29         ;Interpolate Point
#                           #--- PUSHB_1   45        ;PUSH Bytes
#SRP1            45         ;Set Reference Point 1
#                           #--- PUSHB_6   5 17 23 28 38 51 ;PUSH Bytes
#                           #--- DEPTH     #6        ;DEPTH of the stack
#SLOOP           6          ;Set LOOP variable
#IP              51 38 28 23 17 5 ;Interpolate Point
u_x2(54, 35,'tstemw',8, 1,'tstemw',0, 55)
srp0(35)
mdrp0rg(29)
tstemw_1(28)
srp0(1)
mdrp0mrw(20)
head2(14,[51,45])
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   23 29     ;PUSH Bytes
SRP1            29         ;Set Reference Point 1
SRP2            23         ;Set Reference Point 2
                           #--- PUSHB_2   11 33     ;PUSH Bytes
IP              33         ;Interpolate Point
IP              11         ;Interpolate Point
                           #--- PUSHB_1   42        ;PUSH Bytes
SRP1            42         ;Set Reference Point 1
                           #--- PUSHB_1   26        ;PUSH Bytes
IP              26         ;Interpolate Point
                           #--- PUSHB_1   48        ;PUSH Bytes
SRP2            48         ;Set Reference Point 2
                           #--- PUSHB_3   8 35 20   ;PUSH Bytes
IP              20         ;Interpolate Point
IP              35         ;Interpolate Point
IP              8          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E05': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   30 1 0    ;PUSH Bytes
CALL            0 1 30     ;CALL function
                           #--- PUSHB_1   1         ;PUSH Bytes
SHP[rp1]        1          ;SHift Point using reference point
                           #--- PUSHB_3   38 4 0    ;PUSH Bytes
CALL            0 4 38     ;CALL function
                           #--- PUSHB_1   40        ;PUSH Bytes
SHP[rp1]        40         ;SHift Point using reference point
                           #--- PUSHB_5   24 42 30 38 13 ;PUSH Bytes
CALL            13 38 30 42 24 ;CALL function
                           #--- PUSHB_2   24 8      ;PUSH Bytes
MIRP[min,black] cvt_8 24   ;Move Indirect Relative Point
                           #--- PUSHB_5   18 48 30 38 13 ;PUSH Bytes
CALL            13 38 30 48 18 ;CALL function
                           #--- PUSHB_2   18 8      ;PUSH Bytes
MIRP[min,black] cvt_8 18   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   54        ;PUSH Bytes
MDAP[rnd]       54         ;Move Direct Absolute Point
                           #--- PUSHB_1   36        ;PUSH Bytes
MDRP[rp0,rnd,white] 36         ;Move Direct Relative Point
                           #--- PUSHB_2   9 10      ;PUSH Bytes
MIRP[min,black] estemw 9   ;Move Indirect Relative Point
                           #--- PUSHB_1   9         ;PUSH Bytes
SRP0            9          ;Set Reference Point 0
                           #--- PUSHB_2   45 1      ;PUSH Bytes
CALL            1 45       ;CALL function
                           #--- PUSHB_5   21 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 21 ;CALL function
                           #--- PUSHB_1   21        ;PUSH Bytes
SRP0            21         ;Set Reference Point 0
                           #--- PUSHB_2   2 1       ;PUSH Bytes
CALL            1 2        ;CALL function
                           #--- PUSHB_2   1 10      ;PUSH Bytes
MIRP[min,black] estemw 1   ;Move Indirect Relative Point
                           #--- PUSHB_2   55 1      ;PUSH Bytes
CALL            1 55       ;CALL function
                           #--- PUSHB_2   9 36      ;PUSH Bytes
SRP1            36         ;Set Reference Point 1
SRP2            9          ;Set Reference Point 2
                           #--- PUSHB_1   30        ;PUSH Bytes
IP              30         ;Interpolate Point
                           #--- PUSHB_1   45        ;PUSH Bytes
SRP1            45         ;Set Reference Point 1
                           #--- PUSHB_7   6 18 24 29 38 39 51 ;PUSH Bytes
                           #--- DEPTH     #7        ;DEPTH of the stack
SLOOP           7          ;Set LOOP variable
IP              51 39 38 29 24 18 6 ;Interpolate Point
                           #--- PUSHB_1   21        ;PUSH Bytes
SRP2            21         ;Set Reference Point 2
                           #--- PUSHB_2   5 40      ;PUSH Bytes
IP              40         ;Interpolate Point
IP              5          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   24 30     ;PUSH Bytes
SRP1            30         ;Set Reference Point 1
SRP2            24         ;Set Reference Point 2
                           #--- PUSHB_2   12 34     ;PUSH Bytes
IP              34         ;Interpolate Point
IP              12         ;Interpolate Point
                           #--- PUSHB_1   42        ;PUSH Bytes
SRP1            42         ;Set Reference Point 1
                           #--- PUSHB_1   27        ;PUSH Bytes
IP              27         ;Interpolate Point
                           #--- PUSHB_1   48        ;PUSH Bytes
SRP2            48         ;Set Reference Point 2
                           #--- PUSHB_3   9 36 21   ;PUSH Bytes
IP              21         ;Interpolate Point
IP              36         ;Interpolate Point
IP              9          ;Interpolate Point
                           #--- PUSHB_2   38 18     ;PUSH Bytes
SRP1            18         ;Set Reference Point 1
SRP2            38         ;Set Reference Point 2
                           #--- PUSHB_4   6 7 5 39  ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              39 5 7 6   ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E06': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   35 1 0    ;PUSH Bytes
CALL            0 1 35     ;CALL function
                           #--- PUSHB_3   39 1 0    ;PUSH Bytes
CALL            0 1 39     ;CALL function
                           #--- PUSHB_2   62 8      ;PUSH Bytes
MIRP[min,black] cvt_8 62   ;Move Indirect Relative Point
                           #--- PUSHB_3   32 4 0    ;PUSH Bytes
CALL            0 4 32     ;CALL function
                           #--- PUSHB_2   22 24     ;PUSH Bytes
SHP[rp1]        24         ;SHift Point using reference point
SHP[rp1]        22         ;SHift Point using reference point
                           #--- PUSHB_3   10 2 0    ;PUSH Bytes
CALL            0 2 10     ;CALL function
                           #--- PUSHB_2   56 8      ;PUSH Bytes
MIRP[min,black] cvt_8 56   ;Move Indirect Relative Point
                           #--- PUSHB_5   68 45 39 10 13 ;PUSH Bytes
CALL            13 10 39 45 68 ;CALL function
                           #--- PUSHB_2   68 8      ;PUSH Bytes
MIRP[min,black] cvt_8 68   ;Move Indirect Relative Point
                           #--- PUSHB_5   50 16 39 10 13 ;PUSH Bytes
CALL            13 10 39 16 50 ;CALL function
                           #--- PUSHB_2   50 8      ;PUSH Bytes
MIRP[min,black] cvt_8 50   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   74        ;PUSH Bytes
MDAP[rnd]       74         ;Move Direct Absolute Point
                           #--- PUSHB_1   42        ;PUSH Bytes
MDRP[rp0,rnd,white] 42         ;Move Direct Relative Point
                           #--- PUSHB_5   71 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 71 ;CALL function
                           #--- PUSHB_4   59 71 42 8 ;PUSH Bytes
CALL            8 42 71 59 ;CALL function
                           #--- PUSHB_5   19 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 19 ;CALL function
                           #--- PUSHB_1   19        ;PUSH Bytes
MDAP[rnd]       19         ;Move Direct Absolute Point
                           #--- PUSHB_5   59 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 59 ;CALL function
                           #--- PUSHB_1   71        ;PUSH Bytes
SRP0            71         ;Set Reference Point 0
                           #--- PUSHB_2   53 1      ;PUSH Bytes
CALL            1 53       ;CALL function
                           #--- PUSHB_5   13 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 13 ;CALL function
                           #--- PUSHB_1   13        ;PUSH Bytes
SRP0            13         ;Set Reference Point 0
                           #--- PUSHB_2   0 1       ;PUSH Bytes
CALL            1 0        ;CALL function
                           #--- PUSHB_2   27 10     ;PUSH Bytes
MIRP[min,black] estemw 27  ;Move Indirect Relative Point
                           #--- PUSHB_4   29 27 0 8 ;PUSH Bytes
CALL            8 0 27 29  ;CALL function
                           #--- PUSHB_2   47 10     ;PUSH Bytes
MIRP[min,black] estemw 47  ;Move Indirect Relative Point
                           #--- PUSHB_1   47        ;PUSH Bytes
MDAP[rnd]       47         ;Move Direct Absolute Point
                           #--- PUSHB_1   65        ;PUSH Bytes
SHP[rp1]        65         ;SHift Point using reference point
                           #--- PUSHB_2   29 10     ;PUSH Bytes
MIRP[min,black] estemw 29  ;Move Indirect Relative Point
                           #--- PUSHB_1   36        ;PUSH Bytes
SHP[rp2]        36         ;SHift Point using reference point
                           #--- PUSHB_1   27        ;PUSH Bytes
SRP0            27         ;Set Reference Point 0
                           #--- PUSHB_2   31 1      ;PUSH Bytes
CALL            1 31       ;CALL function
                           #--- PUSHB_2   34 10     ;PUSH Bytes
MIRP[min,black] estemw 34  ;Move Indirect Relative Point
                           #--- PUSHB_2   75 1      ;PUSH Bytes
CALL            1 75       ;CALL function
                           #--- PUSHB_2   71 59     ;PUSH Bytes
SRP1            59         ;Set Reference Point 1
SRP2            71         ;Set Reference Point 2
                           #--- PUSHB_7   5 10 16 22 50 56 8 ;PUSH Bytes
                           #--- DEPTH     #7        ;DEPTH of the stack
SLOOP           7          ;Set LOOP variable
IP              8 56 50 22 16 10 5 ;Interpolate Point
                           #--- PUSHB_2   47 53     ;PUSH Bytes
SRP1            53         ;Set Reference Point 1
SRP2            47         ;Set Reference Point 2
                           #--- PUSHB_6   23 4 45 39 62 68 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              68 62 39 45 4 23 ;Interpolate Point
                           #--- PUSHB_2   0 13      ;PUSH Bytes
SRP1            13         ;Set Reference Point 1
SRP2            0          ;Set Reference Point 2
                           #--- PUSHB_1   3         ;PUSH Bytes
IP              3          ;Interpolate Point
                           #--- PUSHB_1   29        ;PUSH Bytes
SRP1            29         ;Set Reference Point 1
                           #--- PUSHB_1   24        ;PUSH Bytes
IP              24         ;Interpolate Point
                           #--- PUSHB_2   31 27     ;PUSH Bytes
SRP1            27         ;Set Reference Point 1
SRP2            31         ;Set Reference Point 2
                           #--- PUSHB_1   35        ;PUSH Bytes
IP              35         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   68 62     ;PUSH Bytes
SRP1            62         ;Set Reference Point 1
SRP2            68         ;Set Reference Point 2
                           #--- PUSHB_3   36 42 31  ;PUSH Bytes
IP              31         ;Interpolate Point
IP              42         ;Interpolate Point
IP              36         ;Interpolate Point
                           #--- PUSHB_1   45        ;PUSH Bytes
SRP1            45         ;Set Reference Point 1
                           #--- PUSHB_1   30        ;PUSH Bytes
IP              30         ;Interpolate Point
                           #--- PUSHB_2   56 50     ;PUSH Bytes
SRP1            50         ;Set Reference Point 1
SRP2            56         ;Set Reference Point 2
                           #--- PUSHB_2   19 13     ;PUSH Bytes
IP              13         ;Interpolate Point
IP              19         ;Interpolate Point
                           #--- PUSHB_1   10        ;PUSH Bytes
SRP1            10         ;Set Reference Point 1
                           #--- PUSHB_4   0 8 4 27  ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              27 4 8 0   ;Interpolate Point
                           #--- PUSHB_1   32        ;PUSH Bytes
SRP2            32         ;Set Reference Point 2
                           #--- PUSHB_3   5 3 23    ;PUSH Bytes
IP              23         ;Interpolate Point
IP              3          ;Interpolate Point
IP              5          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E07': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_2   9 6       ;PUSH Bytes
MIRP[min,black] estemtc 9  ;Move Indirect Relative Point
                           #--- PUSHB_3   21 4 0    ;PUSH Bytes
CALL            0 4 21     ;CALL function
                           #--- PUSHB_2   34 8      ;PUSH Bytes
MIRP[min,black] cvt_8 34   ;Move Indirect Relative Point
                           #--- PUSHB_5   28 15 0 21 13 ;PUSH Bytes
CALL            13 21 0 15 28 ;CALL function
                           #--- PUSHB_2   28 8      ;PUSH Bytes
MIRP[min,black] cvt_8 28   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   40        ;PUSH Bytes
MDAP[rnd]       40         ;Move Direct Absolute Point
                           #--- PUSHB_1   18        ;PUSH Bytes
MDRP[rp0,rnd,white] 18         ;Move Direct Relative Point
                           #--- PUSHB_5   37 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 37 ;CALL function
                           #--- PUSHB_1   37        ;PUSH Bytes
SRP0            37         ;Set Reference Point 0
                           #--- PUSHB_2   12 1      ;PUSH Bytes
CALL            1 12       ;CALL function
                           #--- PUSHB_1   31        ;PUSH Bytes
SHP[rp2]        31         ;SHift Point using reference point
                           #--- PUSHB_2   25 10     ;PUSH Bytes
MIRP[min,black] estemw 25  ;Move Indirect Relative Point
                           #--- PUSHB_2   41 1      ;PUSH Bytes
CALL            1 41       ;CALL function
                           #--- PUSHB_2   12 37     ;PUSH Bytes
SRP1            37         ;Set Reference Point 1
SRP2            12         ;Set Reference Point 2
                           #--- PUSHB_6   9 0 15 21 28 34 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              34 28 21 15 0 9 ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   15 9      ;PUSH Bytes
SRP1            9          ;Set Reference Point 1
SRP2            15         ;Set Reference Point 2
                           #--- PUSHB_1   4         ;PUSH Bytes
IP              4          ;Interpolate Point
                           #--- PUSHB_1   28        ;PUSH Bytes
SRP1            28         ;Set Reference Point 1
                           #--- PUSHB_1   13        ;PUSH Bytes
IP              13         ;Interpolate Point
                           #--- PUSHB_1   34        ;PUSH Bytes
SRP2            34         ;Set Reference Point 2
                           #--- PUSHB_1   18        ;PUSH Bytes
IP              18         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E08': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   25 1 0    ;PUSH Bytes
CALL            0 1 25     ;CALL function
                           #--- PUSHB_2   4 6       ;PUSH Bytes
MIRP[min,black] estemtc 4  ;Move Indirect Relative Point
                           #--- PUSHB_3   18 4 0    ;PUSH Bytes
CALL            0 4 18     ;CALL function
                           #--- PUSHB_2   11 6      ;PUSH Bytes
MIRP[min,black] estemtc 11 ;Move Indirect Relative Point
                           #--- PUSHB_5   31 40 25 18 13 ;PUSH Bytes
CALL            13 18 25 40 31 ;CALL function
                           #--- PUSHB_2   31 8      ;PUSH Bytes
MIRP[min,black] cvt_8 31   ;Move Indirect Relative Point
                           #--- PUSHB_5   37 46 25 18 13 ;PUSH Bytes
CALL            13 18 25 46 37 ;CALL function
                           #--- PUSHB_2   37 8      ;PUSH Bytes
MIRP[min,black] cvt_8 37   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   52        ;PUSH Bytes
MDAP[rnd]       52         ;Move Direct Absolute Point
                           #--- PUSHB_1   34        ;PUSH Bytes
MDRP[rp0,rnd,white] 34         ;Move Direct Relative Point
                           #--- PUSHB_5   49 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 49 ;CALL function
                           #--- PUSHB_1   49        ;PUSH Bytes
SRP0            49         ;Set Reference Point 0
                           #--- PUSHB_2   28 1      ;PUSH Bytes
CALL            1 28       ;CALL function
                           #--- PUSHB_1   43        ;PUSH Bytes
SHP[rp2]        43         ;SHift Point using reference point
                           #--- PUSHB_2   1 10      ;PUSH Bytes
MIRP[min,black] estemw 1   ;Move Indirect Relative Point
                           #--- PUSHB_1   1         ;PUSH Bytes
SRP0            1          ;Set Reference Point 0
                           #--- PUSHB_2   7 1       ;PUSH Bytes
CALL            1 7        ;CALL function
                           #--- PUSHB_2   22 10     ;PUSH Bytes
MIRP[min,black] estemw 22  ;Move Indirect Relative Point
                           #--- PUSHB_2   53 1      ;PUSH Bytes
CALL            1 53       ;CALL function
                           #--- PUSHB_2   49 34     ;PUSH Bytes
SRP1            34         ;Set Reference Point 1
SRP2            49         ;Set Reference Point 2
                           #--- PUSHB_1   14        ;PUSH Bytes
IP              14         ;Interpolate Point
                           #--- PUSHB_1   28        ;PUSH Bytes
SRP1            28         ;Set Reference Point 1
                           #--- PUSHB_4   31 37 40 46 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              46 40 37 31 ;Interpolate Point
                           #--- PUSHB_1   1         ;PUSH Bytes
SRP2            1          ;Set Reference Point 2
                           #--- PUSHB_2   11 18     ;PUSH Bytes
IP              18         ;Interpolate Point
IP              11         ;Interpolate Point
                           #--- PUSHB_1   7         ;PUSH Bytes
SRP1            7          ;Set Reference Point 1
                           #--- PUSHB_1   25        ;PUSH Bytes
IP              25         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   40 31     ;PUSH Bytes
SRP1            31         ;Set Reference Point 1
SRP2            40         ;Set Reference Point 2
                           #--- PUSHB_2   1 29      ;PUSH Bytes
IP              29         ;Interpolate Point
IP              1          ;Interpolate Point
                           #--- PUSHB_1   46        ;PUSH Bytes
SRP1            46         ;Set Reference Point 1
                           #--- PUSHB_2   0 34      ;PUSH Bytes
IP              34         ;Interpolate Point
IP              0          ;Interpolate Point
                           #--- PUSHB_2   11 37     ;PUSH Bytes
SRP1            37         ;Set Reference Point 1
SRP2            11         ;Set Reference Point 2
                           #--- PUSHB_2   14 15     ;PUSH Bytes
IP              15         ;Interpolate Point
IP              14         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E09': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_3   36 1 0    ;PUSH Bytes
CALL            0 1 36     ;CALL function
                           #--- PUSHB_2   52 8      ;PUSH Bytes
MIRP[min,black] cvt_8 52   ;Move Indirect Relative Point
                           #--- PUSHB_3   26 4 0    ;PUSH Bytes
CALL            0 4 26     ;CALL function
                           #--- PUSHB_2   19 6      ;PUSH Bytes
MIRP[min,black] estemtc 19 ;Move Indirect Relative Point
                           #--- PUSHB_5   4 40 36 26 13 ;PUSH Bytes
CALL            13 26 36 40 4 ;CALL function
                           #--- PUSHB_2   4 8       ;PUSH Bytes
MIRP[min,black] cvt_8 4    ;Move Indirect Relative Point
                           #--- PUSHB_5   10 46 36 26 13 ;PUSH Bytes
CALL            13 26 36 46 10 ;CALL function
                           #--- PUSHB_2   10 8      ;PUSH Bytes
MIRP[min,black] cvt_8 10   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   64        ;PUSH Bytes
MDAP[rnd]       64         ;Move Direct Absolute Point
                           #--- PUSHB_1   7         ;PUSH Bytes
MDRP[rp0,rnd,white] 7          ;Move Direct Relative Point
                           #--- PUSHB_1   23        ;PUSH Bytes
SHP[rp2]        23         ;SHift Point using reference point
                           #--- PUSHB_5   49 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 49 ;CALL function
                           #--- PUSHB_1   49        ;PUSH Bytes
SRP0            49         ;Set Reference Point 0
                           #--- PUSHB_2   2 1       ;PUSH Bytes
CALL            1 2        ;CALL function
                           #--- PUSHB_1   43        ;PUSH Bytes
SHP[rp2]        43         ;SHift Point using reference point
                           #--- PUSHB_2   14 10     ;PUSH Bytes
MIRP[min,black] estemw 14  ;Move Indirect Relative Point
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP0            14         ;Set Reference Point 0
                           #--- PUSHB_2   15 1      ;PUSH Bytes
CALL            1 15       ;CALL function
                           #--- PUSHB_2   30 10     ;PUSH Bytes
MIRP[min,black] estemw 30  ;Move Indirect Relative Point
                           #--- PUSHB_1   30        ;PUSH Bytes
SRP0            30         ;Set Reference Point 0
                           #--- PUSHB_2   55 1      ;PUSH Bytes
CALL            1 55       ;CALL function
                           #--- PUSHB_5   33 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 33 ;CALL function
                           #--- PUSHB_2   65 1      ;PUSH Bytes
CALL            1 65       ;CALL function
                           #--- PUSHB_2   49 7      ;PUSH Bytes
SRP1            7          ;Set Reference Point 1
SRP2            49         ;Set Reference Point 2
                           #--- PUSHB_1   22        ;PUSH Bytes
IP              22         ;Interpolate Point
                           #--- PUSHB_1   2         ;PUSH Bytes
SRP1            2          ;Set Reference Point 1
                           #--- PUSHB_4   4 10 40 46 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              46 40 10 4 ;Interpolate Point
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP2            14         ;Set Reference Point 2
                           #--- PUSHB_1   0         ;PUSH Bytes
IP              0          ;Interpolate Point
                           #--- PUSHB_1   15        ;PUSH Bytes
SRP1            15         ;Set Reference Point 1
                           #--- PUSHB_3   19 26 39  ;PUSH Bytes
IP              39         ;Interpolate Point
IP              26         ;Interpolate Point
IP              19         ;Interpolate Point
                           #--- PUSHB_1   30        ;PUSH Bytes
SRP2            30         ;Set Reference Point 2
                           #--- PUSHB_4   36 52 58 61 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              61 58 52 36 ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   4 52      ;PUSH Bytes
SRP1            52         ;Set Reference Point 1
SRP2            4          ;Set Reference Point 2
                           #--- PUSHB_4   14 33 39 58 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              58 39 33 14 ;Interpolate Point
                           #--- PUSHB_1   40        ;PUSH Bytes
SRP1            40         ;Set Reference Point 1
                           #--- PUSHB_3   2 15 30   ;PUSH Bytes
IP              30         ;Interpolate Point
IP              15         ;Interpolate Point
IP              2          ;Interpolate Point
                           #--- PUSHB_1   46        ;PUSH Bytes
SRP2            46         ;Set Reference Point 2
                           #--- PUSHB_1   7         ;PUSH Bytes
IP              7          ;Interpolate Point
                           #--- PUSHB_2   19 10     ;PUSH Bytes
SRP1            10         ;Set Reference Point 1
SRP2            19         ;Set Reference Point 2
                           #--- PUSHB_2   22 23     ;PUSH Bytes
IP              23         ;Interpolate Point
IP              22         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E0A': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_2   42 9      ;PUSH Bytes
MIRP[min,black] estemt 42  ;Move Indirect Relative Point
                           #--- PUSHB_3   21 4 0    ;PUSH Bytes
CALL            0 4 21     ;CALL function
                           #--- PUSHB_5   7 8 0 36 4 ;PUSH Bytes
CALL            4 36 0 8 7 ;CALL function
                           #--- PUSHB_5   43 15 1 21 13 ;PUSH Bytes
CALL            13 21 1 15 43 ;CALL function
                           #--- PUSHB_2   43 8      ;PUSH Bytes
MIRP[min,black] cvt_8 43   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   55        ;PUSH Bytes
MDAP[rnd]       55         ;Move Direct Absolute Point
                           #--- PUSHB_1   18        ;PUSH Bytes
MDRP[rp0,rnd,white] 18         ;Move Direct Relative Point
                           #--- PUSHB_5   52 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 52 ;CALL function
                           #--- PUSHB_1   52        ;PUSH Bytes
SRP0            52         ;Set Reference Point 0
                           #--- PUSHB_2   2 1       ;PUSH Bytes
CALL            1 2        ;CALL function
                           #--- PUSHB_2   42 10     ;PUSH Bytes
MIRP[min,black] estemw 42  ;Move Indirect Relative Point
                           #--- PUSHB_4   12 42 2 8 ;PUSH Bytes
CALL            8 2 42 12  ;CALL function
                           #--- PUSHB_5   46 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 46 ;CALL function
                           #--- PUSHB_1   46        ;PUSH Bytes
MDAP[rnd]       46         ;Move Direct Absolute Point
                           #--- PUSHB_5   12 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 12 ;CALL function
                           #--- PUSHB_1   42        ;PUSH Bytes
SRP0            42         ;Set Reference Point 0
                           #--- PUSHB_2   36 1      ;PUSH Bytes
CALL            1 36       ;CALL function
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_1   27        ;PUSH Bytes
DUP             27         ;DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
SRP1            &_DUP_2    ;Set Reference Point 1
                           #--- PUSHB_2   30 10     ;PUSH Bytes
MIRP[min,black] estemw 30  ;Move Indirect Relative Point
                           #--- PUSHB_2   56 1      ;PUSH Bytes
CALL            1 56       ;CALL function
                           #--- PUSHB_2   46 52     ;PUSH Bytes
SRP1            52         ;Set Reference Point 1
SRP2            46         ;Set Reference Point 2
                           #--- PUSHB_2   15 9      ;PUSH Bytes
IP              9          ;Interpolate Point
IP              15         ;Interpolate Point
                           #--- PUSHB_2   12 2      ;PUSH Bytes
SRP1            2          ;Set Reference Point 1
SRP2            12         ;Set Reference Point 2
                           #--- PUSHB_2   7 21      ;PUSH Bytes
IP              21         ;Interpolate Point
IP              7          ;Interpolate Point
                           #--- PUSHB_1   42        ;PUSH Bytes
SRP1            42         ;Set Reference Point 1
                           #--- PUSHB_1   4         ;PUSH Bytes
IP              4          ;Interpolate Point
                           #--- PUSHB_1   36        ;PUSH Bytes
SRP2            36         ;Set Reference Point 2
                           #--- PUSHB_2   24 33     ;PUSH Bytes
IP              33         ;Interpolate Point
IP              24         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   7 43      ;PUSH Bytes
SRP1            43         ;Set Reference Point 1
SRP2            7          ;Set Reference Point 2
                           #--- PUSHB_7   4 9 18 24 33 39 49 ;PUSH Bytes
                           #--- DEPTH     #7        ;DEPTH of the stack
SLOOP           7          ;Set LOOP variable
IP              49 39 33 24 18 9 4 ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E0B': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_2   49 9      ;PUSH Bytes
MIRP[min,black] estemt 49  ;Move Indirect Relative Point
                           #--- PUSHB_3   26 4 0    ;PUSH Bytes
CALL            0 4 26     ;CALL function
                           #--- PUSHB_2   28 34     ;PUSH Bytes
SHP[rp1]        34         ;SHift Point using reference point
SHP[rp1]        28         ;SHift Point using reference point
                           #--- PUSHB_3   14 2 0    ;PUSH Bytes
CALL            0 2 14     ;CALL function
                           #--- PUSHB_1   31        ;PUSH Bytes
SHP[rp1]        31         ;SHift Point using reference point
                           #--- PUSHB_2   56 8      ;PUSH Bytes
MIRP[min,black] cvt_8 56   ;Move Indirect Relative Point
                           #--- PUSHB_5   50 20 1 14 13 ;PUSH Bytes
CALL            13 14 1 20 50 ;CALL function
                           #--- PUSHB_2   50 8      ;PUSH Bytes
MIRP[min,black] cvt_8 50   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   62        ;PUSH Bytes
MDAP[rnd]       62         ;Move Direct Absolute Point
                           #--- PUSHB_1   23        ;PUSH Bytes
MDRP[rp0,rnd,white] 23         ;Move Direct Relative Point
                           #--- PUSHB_5   59 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 59 ;CALL function
                           #--- PUSHB_1   59        ;PUSH Bytes
SRP0            59         ;Set Reference Point 0
                           #--- PUSHB_2   2 1       ;PUSH Bytes
CALL            1 2        ;CALL function
                           #--- PUSHB_2   49 10     ;PUSH Bytes
MIRP[min,black] estemw 49  ;Move Indirect Relative Point
                           #--- PUSHB_4   17 49 2 8 ;PUSH Bytes
CALL            8 2 49 17  ;CALL function
                           #--- PUSHB_5   53 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 53 ;CALL function
                           #--- PUSHB_1   53        ;PUSH Bytes
MDAP[rnd]       53         ;Move Direct Absolute Point
                           #--- PUSHB_5   17 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 17 ;CALL function
                           #--- PUSHB_1   49        ;PUSH Bytes
SRP0            49         ;Set Reference Point 0
                           #--- PUSHB_2   43 1      ;PUSH Bytes
CALL            1 43       ;CALL function
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_1   34        ;PUSH Bytes
DUP             34         ;DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
SRP1            &_DUP_2    ;Set Reference Point 1
                           #--- PUSHB_2   37 10     ;PUSH Bytes
MIRP[min,black] estemw 37  ;Move Indirect Relative Point
                           #--- PUSHB_2   63 1      ;PUSH Bytes
CALL            1 63       ;CALL function
                           #--- PUSHB_2   53 59     ;PUSH Bytes
SRP1            59         ;Set Reference Point 1
SRP2            53         ;Set Reference Point 2
                           #--- PUSHB_5   9 14 20 26 12 ;PUSH Bytes
                           #--- DEPTH     #5        ;DEPTH of the stack
SLOOP           5          ;Set LOOP variable
IP              12 26 20 14 9 ;Interpolate Point
                           #--- PUSHB_1   2         ;PUSH Bytes
SRP1            2          ;Set Reference Point 1
                           #--- PUSHB_2   8 27      ;PUSH Bytes
IP              27         ;Interpolate Point
IP              8          ;Interpolate Point
                           #--- PUSHB_2   49 17     ;PUSH Bytes
SRP1            17         ;Set Reference Point 1
SRP2            49         ;Set Reference Point 2
                           #--- PUSHB_3   7 4 28    ;PUSH Bytes
IP              28         ;Interpolate Point
IP              4          ;Interpolate Point
IP              7          ;Interpolate Point
                           #--- PUSHB_1   43        ;PUSH Bytes
SRP1            43         ;Set Reference Point 1
                           #--- PUSHB_2   31 40     ;PUSH Bytes
IP              40         ;Interpolate Point
IP              31         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   56 50     ;PUSH Bytes
SRP1            50         ;Set Reference Point 1
SRP2            56         ;Set Reference Point 2
                           #--- PUSHB_3   23 17 46  ;PUSH Bytes
IP              46         ;Interpolate Point
IP              17         ;Interpolate Point
IP              23         ;Interpolate Point
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP1            14         ;Set Reference Point 1
                           #--- PUSHB_4   4 12 8 40 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              40 8 12 4  ;Interpolate Point
                           #--- PUSHB_1   26        ;PUSH Bytes
SRP2            26         ;Set Reference Point 2
                           #--- PUSHB_3   9 7 27    ;PUSH Bytes
IP              27         ;Interpolate Point
IP              7          ;Interpolate Point
IP              9          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E0C': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_3   31 1 0    ;PUSH Bytes
CALL            0 1 31     ;CALL function
                           #--- PUSHB_1   5         ;PUSH Bytes
SHP[rp1]        5          ;SHift Point using reference point
                           #--- PUSHB_2   49 8      ;PUSH Bytes
MIRP[min,black] cvt_8 49   ;Move Indirect Relative Point
                           #--- PUSHB_1   61        ;PUSH Bytes
SHP[rp2]        61         ;SHift Point using reference point
                           #--- PUSHB_3   47 4 0    ;PUSH Bytes
CALL            0 4 47     ;CALL function
                           #--- PUSHB_3   41 4 0    ;PUSH Bytes
CALL            0 4 41     ;CALL function
                           #--- PUSHB_2   15 6      ;PUSH Bytes
MIRP[min,black] estemtc 15 ;Move Indirect Relative Point
                           #--- PUSHB_5   55 25 31 41 13 ;PUSH Bytes
CALL            13 41 31 25 55 ;CALL function
                           #--- PUSHB_2   55 8      ;PUSH Bytes
MIRP[min,black] cvt_8 55   ;Move Indirect Relative Point
                           #--- PUSHB_1   67        ;PUSH Bytes
SHP[rp2]        67         ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   73        ;PUSH Bytes
MDAP[rnd]       73         ;Move Direct Absolute Point
                           #--- PUSHB_1   35        ;PUSH Bytes
MDRP[rp0,rnd,white] 35         ;Move Direct Relative Point
                           #--- PUSHB_2   23 10     ;PUSH Bytes
MIRP[min,black] estemw 23  ;Move Indirect Relative Point
                           #--- PUSHB_1   58        ;PUSH Bytes
SHP[rp2]        58         ;SHift Point using reference point
                           #--- PUSHB_1   23        ;PUSH Bytes
SRP0            23         ;Set Reference Point 0
                           #--- PUSHB_2   52 1      ;PUSH Bytes
CALL            1 52       ;CALL function
                           #--- PUSHB_5   28 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 28 ;CALL function
                           #--- PUSHB_1   28        ;PUSH Bytes
SRP0            28         ;Set Reference Point 0
                           #--- PUSHB_2   8 1       ;PUSH Bytes
CALL            1 8        ;CALL function
                           #--- PUSHB_5   70 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 70 ;CALL function
                           #--- PUSHB_1   70        ;PUSH Bytes
SRP0            70         ;Set Reference Point 0
                           #--- PUSHB_2   11 1      ;PUSH Bytes
CALL            1 11       ;CALL function
                           #--- PUSHB_2   45 10     ;PUSH Bytes
MIRP[min,black] estemw 45  ;Move Indirect Relative Point
                           #--- PUSHB_1   45        ;PUSH Bytes
SRP0            45         ;Set Reference Point 0
                           #--- PUSHB_2   46 1      ;PUSH Bytes
CALL            1 46       ;CALL function
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   74 1      ;PUSH Bytes
CALL            1 74       ;CALL function
                           #--- PUSHB_2   23 35     ;PUSH Bytes
SRP1            35         ;Set Reference Point 1
SRP2            23         ;Set Reference Point 2
                           #--- PUSHB_2   18 37     ;PUSH Bytes
IP              37         ;Interpolate Point
IP              18         ;Interpolate Point
                           #--- PUSHB_1   52        ;PUSH Bytes
SRP1            52         ;Set Reference Point 1
                           #--- PUSHB_5   19 25 31 49 55 ;PUSH Bytes
                           #--- DEPTH     #5        ;DEPTH of the stack
SLOOP           5          ;Set LOOP variable
IP              55 49 31 25 19 ;Interpolate Point
                           #--- PUSHB_1   28        ;PUSH Bytes
SRP2            28         ;Set Reference Point 2
                           #--- PUSHB_2   15 41     ;PUSH Bytes
IP              41         ;Interpolate Point
IP              15         ;Interpolate Point
                           #--- PUSHB_2   45 11     ;PUSH Bytes
SRP1            11         ;Set Reference Point 1
SRP2            45         ;Set Reference Point 2
                           #--- PUSHB_4   5 61 64 67 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              67 64 61 5 ;Interpolate Point
                           #--- PUSHB_1   46        ;PUSH Bytes
SRP1            46         ;Set Reference Point 1
                           #--- PUSHB_1   2         ;PUSH Bytes
IP              2          ;Interpolate Point
                           #--- PUSHB_1   0         ;PUSH Bytes
SRP2            0          ;Set Reference Point 2
                           #--- PUSHB_1   1         ;PUSH Bytes
IP              1          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   55 49     ;PUSH Bytes
SRP1            49         ;Set Reference Point 1
SRP2            55         ;Set Reference Point 2
                           #--- PUSHB_6   8 28 2 46 64 70 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              70 64 46 2 28 8 ;Interpolate Point
                           #--- PUSHB_1   25        ;PUSH Bytes
SRP1            25         ;Set Reference Point 1
                           #--- PUSHB_3   11 23 45  ;PUSH Bytes
IP              45         ;Interpolate Point
IP              23         ;Interpolate Point
IP              11         ;Interpolate Point
                           #--- PUSHB_1   15        ;PUSH Bytes
SRP2            15         ;Set Reference Point 2
                           #--- PUSHB_3   20 37 38  ;PUSH Bytes
IP              38         ;Interpolate Point
IP              37         ;Interpolate Point
IP              20         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E0D': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   11 1 0    ;PUSH Bytes
CALL            0 1 11     ;CALL function
                           #--- PUSHB_2   70 8      ;PUSH Bytes
MIRP[min,black] cvt_8 70   ;Move Indirect Relative Point
                           #--- PUSHB_3   35 1 0    ;PUSH Bytes
CALL            0 1 35     ;CALL function
                           #--- PUSHB_2   54 8      ;PUSH Bytes
MIRP[min,black] cvt_8 54   ;Move Indirect Relative Point
                           #--- PUSHB_3   50 4 0    ;PUSH Bytes
CALL            0 4 50     ;CALL function
                           #--- PUSHB_2   24 6      ;PUSH Bytes
MIRP[min,black] estemtc 24 ;Move Indirect Relative Point
                           #--- PUSHB_1   5         ;PUSH Bytes
MDAP[rnd]       5          ;Move Direct Absolute Point
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_2   66 8      ;PUSH Bytes
MIRP[min,black] cvt_8 66   ;Move Indirect Relative Point
                           #--- PUSHB_5   60 41 35 50 13 ;PUSH Bytes
CALL            13 50 35 41 60 ;CALL function
                           #--- PUSHB_2   60 8      ;PUSH Bytes
MIRP[min,black] cvt_8 60   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   76        ;PUSH Bytes
MDAP[rnd]       76         ;Move Direct Absolute Point
                           #--- PUSHB_1   38        ;PUSH Bytes
MDRP[rp0,rnd,white] 38         ;Move Direct Relative Point
                           #--- PUSHB_5   63 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 63 ;CALL function
                           #--- PUSHB_1   63        ;PUSH Bytes
SRP0            63         ;Set Reference Point 0
                           #--- PUSHB_2   43 1      ;PUSH Bytes
CALL            1 43       ;CALL function
                           #--- PUSHB_2   31 10     ;PUSH Bytes
MIRP[min,black] estemw 31  ;Move Indirect Relative Point
                           #--- PUSHB_1   73        ;PUSH Bytes
SHP[rp2]        73         ;SHift Point using reference point
                           #--- PUSHB_1   31        ;PUSH Bytes
SRP0            31         ;Set Reference Point 0
                           #--- PUSHB_2   57 10     ;PUSH Bytes
MIRP[min,black] estemw 57  ;Move Indirect Relative Point
                           #--- PUSHB_1   57        ;PUSH Bytes
MDAP[rnd]       57         ;Move Direct Absolute Point
                           #--- PUSHB_1   31        ;PUSH Bytes
SRP0            31         ;Set Reference Point 0
                           #--- PUSHB_5   8 10 0 30 4 ;PUSH Bytes
CALL            4 30 0 10 8 ;CALL function
                           #--- PUSHB_1   8         ;PUSH Bytes
MDAP[rnd]       8          ;Move Direct Absolute Point
                           #--- PUSHB_1   31        ;PUSH Bytes
SRP0            31         ;Set Reference Point 0
                           #--- PUSHB_2   20 1      ;PUSH Bytes
CALL            1 20       ;CALL function
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   77 1      ;PUSH Bytes
CALL            1 77       ;CALL function
                           #--- PUSHB_2   63 38     ;PUSH Bytes
SRP1            38         ;Set Reference Point 1
SRP2            63         ;Set Reference Point 2
                           #--- PUSHB_1   47        ;PUSH Bytes
IP              47         ;Interpolate Point
                           #--- PUSHB_1   43        ;PUSH Bytes
SRP1            43         ;Set Reference Point 1
                           #--- PUSHB_4   35 41 54 60 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              60 54 41 35 ;Interpolate Point
                           #--- PUSHB_2   31 8      ;PUSH Bytes
SRP1            8          ;Set Reference Point 1
SRP2            31         ;Set Reference Point 2
                           #--- PUSHB_2   27 46     ;PUSH Bytes
IP              46         ;Interpolate Point
IP              27         ;Interpolate Point
                           #--- PUSHB_1   20        ;PUSH Bytes
SRP1            20         ;Set Reference Point 1
                           #--- PUSHB_7   1 5 11 24 28 50 68 ;PUSH Bytes
                           #--- DEPTH     #7        ;DEPTH of the stack
SLOOP           7          ;Set LOOP variable
IP              68 50 28 24 11 5 1 ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   70 66     ;PUSH Bytes
SRP1            66         ;Set Reference Point 1
SRP2            70         ;Set Reference Point 2
                           #--- PUSHB_3   8 3 20    ;PUSH Bytes
IP              20         ;Interpolate Point
IP              3          ;Interpolate Point
IP              8          ;Interpolate Point
                           #--- PUSHB_1   35        ;PUSH Bytes
SRP1            35         ;Set Reference Point 1
                           #--- PUSHB_1   18        ;PUSH Bytes
IP              18         ;Interpolate Point
                           #--- PUSHB_2   54 11     ;PUSH Bytes
SRP1            11         ;Set Reference Point 1
SRP2            54         ;Set Reference Point 2
                           #--- PUSHB_1   16        ;PUSH Bytes
IP              16         ;Interpolate Point
                           #--- PUSHB_1   60        ;PUSH Bytes
SRP1            60         ;Set Reference Point 1
                           #--- PUSHB_3   32 38 15  ;PUSH Bytes
IP              15         ;Interpolate Point
IP              38         ;Interpolate Point
IP              32         ;Interpolate Point
                           #--- PUSHB_1   41        ;PUSH Bytes
SRP2            41         ;Set Reference Point 2
                           #--- PUSHB_1   43        ;PUSH Bytes
IP              43         ;Interpolate Point
                           #--- PUSHB_1   24        ;PUSH Bytes
SRP1            24         ;Set Reference Point 1
                           #--- PUSHB_3   31 46 47  ;PUSH Bytes
IP              47         ;Interpolate Point
IP              46         ;Interpolate Point
IP              31         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E0F': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   41 1 0    ;PUSH Bytes
CALL            0 1 41     ;CALL function
                           #--- PUSHB_2   60 8      ;PUSH Bytes
MIRP[min,black] cvt_8 60   ;Move Indirect Relative Point
                           #--- PUSHB_3   56 4 0    ;PUSH Bytes
CALL            0 4 56     ;CALL function
                           #--- PUSHB_2   30 6      ;PUSH Bytes
MIRP[min,black] estemtc 30 ;Move Indirect Relative Point
                           #--- PUSHB_1   8         ;PUSH Bytes
MDAP[rnd]       8          ;Move Direct Absolute Point
                           #--- PUSHB_2   0 3       ;PUSH Bytes
SHP[rp1]        3          ;SHift Point using reference point
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_2   72 8      ;PUSH Bytes
MIRP[min,black] cvt_8 72   ;Move Indirect Relative Point
                           #--- PUSHB_1   76        ;PUSH Bytes
MDAP[rnd]       76         ;Move Direct Absolute Point
                           #--- PUSHB_2   14 8      ;PUSH Bytes
MIRP[min,black] cvt_8 14   ;Move Indirect Relative Point
                           #--- PUSHB_5   66 47 41 56 13 ;PUSH Bytes
CALL            13 56 41 47 66 ;CALL function
                           #--- PUSHB_2   66 8      ;PUSH Bytes
MIRP[min,black] cvt_8 66   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   82        ;PUSH Bytes
MDAP[rnd]       82         ;Move Direct Absolute Point
                           #--- PUSHB_1   44        ;PUSH Bytes
MDRP[rp0,rnd,white] 44         ;Move Direct Relative Point
                           #--- PUSHB_5   69 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 69 ;CALL function
                           #--- PUSHB_1   69        ;PUSH Bytes
SRP0            69         ;Set Reference Point 0
                           #--- PUSHB_2   49 1      ;PUSH Bytes
CALL            1 49       ;CALL function
                           #--- PUSHB_2   37 10     ;PUSH Bytes
MIRP[min,black] estemw 37  ;Move Indirect Relative Point
                           #--- PUSHB_1   37        ;PUSH Bytes
SRP0            37         ;Set Reference Point 0
                           #--- PUSHB_2   63 10     ;PUSH Bytes
MIRP[min,black] estemw 63  ;Move Indirect Relative Point
                           #--- PUSHB_1   63        ;PUSH Bytes
MDAP[rnd]       63         ;Move Direct Absolute Point
                           #--- PUSHB_1   37        ;PUSH Bytes
SRP0            37         ;Set Reference Point 0
                           #--- PUSHB_2   18 1      ;PUSH Bytes
CALL            1 18       ;CALL function
                           #--- PUSHB_5   19 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 19 ;CALL function
                           #--- PUSHB_1   19        ;PUSH Bytes
SRP0            19         ;Set Reference Point 0
                           #--- PUSHB_2   26 1      ;PUSH Bytes
CALL            1 26       ;CALL function
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   83 1      ;PUSH Bytes
CALL            1 83       ;CALL function
                           #--- PUSHB_2   69 44     ;PUSH Bytes
SRP1            44         ;Set Reference Point 1
SRP2            69         ;Set Reference Point 2
                           #--- PUSHB_1   53        ;PUSH Bytes
IP              53         ;Interpolate Point
                           #--- PUSHB_1   49        ;PUSH Bytes
SRP1            49         ;Set Reference Point 1
                           #--- PUSHB_5   41 47 11 60 66 ;PUSH Bytes
                           #--- DEPTH     #5        ;DEPTH of the stack
SLOOP           5          ;Set LOOP variable
IP              66 60 11 47 41 ;Interpolate Point
                           #--- PUSHB_2   37 63     ;PUSH Bytes
SRP1            63         ;Set Reference Point 1
SRP2            37         ;Set Reference Point 2
                           #--- PUSHB_6   14 8 33 52 72 79 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              79 72 52 33 8 14 ;Interpolate Point
                           #--- PUSHB_1   18        ;PUSH Bytes
SRP1            18         ;Set Reference Point 1
                           #--- PUSHB_2   16 74     ;PUSH Bytes
IP              74         ;Interpolate Point
IP              16         ;Interpolate Point
                           #--- PUSHB_1   19        ;PUSH Bytes
SRP2            19         ;Set Reference Point 2
                           #--- PUSHB_7   4 6 21 30 34 35 56 ;PUSH Bytes
                           #--- DEPTH     #7        ;DEPTH of the stack
SLOOP           7          ;Set LOOP variable
IP              56 35 34 30 21 6 4 ;Interpolate Point
                           #--- PUSHB_1   26        ;PUSH Bytes
SRP1            26         ;Set Reference Point 1
                           #--- PUSHB_3   1 3 23    ;PUSH Bytes
IP              23         ;Interpolate Point
IP              3          ;Interpolate Point
IP              1          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   72 8      ;PUSH Bytes
SRP1            8          ;Set Reference Point 1
SRP2            72         ;Set Reference Point 2
                           #--- PUSHB_2   2 6       ;PUSH Bytes
IP              6          ;Interpolate Point
IP              2          ;Interpolate Point
                           #--- PUSHB_1   76        ;PUSH Bytes
SRP1            76         ;Set Reference Point 1
                           #--- PUSHB_3   11 26 23  ;PUSH Bytes
IP              23         ;Interpolate Point
IP              26         ;Interpolate Point
IP              11         ;Interpolate Point
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP2            14         ;Set Reference Point 2
                           #--- PUSHB_4   16 21 24 25 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              25 24 21 16 ;Interpolate Point
                           #--- PUSHB_2   60 41     ;PUSH Bytes
SRP1            41         ;Set Reference Point 1
SRP2            60         ;Set Reference Point 2
                           #--- PUSHB_1   19        ;PUSH Bytes
IP              19         ;Interpolate Point
                           #--- PUSHB_1   66        ;PUSH Bytes
SRP1            66         ;Set Reference Point 1
                           #--- PUSHB_3   38 44 18  ;PUSH Bytes
IP              18         ;Interpolate Point
IP              44         ;Interpolate Point
IP              38         ;Interpolate Point
                           #--- PUSHB_1   47        ;PUSH Bytes
SRP2            47         ;Set Reference Point 2
                           #--- PUSHB_1   49        ;PUSH Bytes
IP              49         ;Interpolate Point
                           #--- PUSHB_1   30        ;PUSH Bytes
SRP1            30         ;Set Reference Point 1
                           #--- PUSHB_3   37 52 53  ;PUSH Bytes
IP              53         ;Interpolate Point
IP              52         ;Interpolate Point
IP              37         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E10': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   11 1 0    ;PUSH Bytes
CALL            0 1 11     ;CALL function
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_3   44 4 0    ;PUSH Bytes
CALL            0 4 44     ;CALL function
                           #--- PUSHB_2   36 38     ;PUSH Bytes
SHP[rp1]        38         ;SHift Point using reference point
SHP[rp1]        36         ;SHift Point using reference point
                           #--- PUSHB_2   5 6       ;PUSH Bytes
MIRP[min,black] estemtc 5  ;Move Indirect Relative Point
                           #--- PUSHB_3   24 2 0    ;PUSH Bytes
CALL            0 2 24     ;CALL function
                           #--- PUSHB_2   54 8      ;PUSH Bytes
MIRP[min,black] cvt_8 54   ;Move Indirect Relative Point
                           #--- PUSHB_5   48 30 11 24 13 ;PUSH Bytes
CALL            13 24 11 30 48 ;CALL function
                           #--- PUSHB_2   48 8      ;PUSH Bytes
MIRP[min,black] cvt_8 48   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   60        ;PUSH Bytes
MDAP[rnd]       60         ;Move Direct Absolute Point
                           #--- PUSHB_1   33        ;PUSH Bytes
MDRP[rp0,rnd,white] 33         ;Move Direct Relative Point
                           #--- PUSHB_5   57 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 57 ;CALL function
                           #--- PUSHB_1   57        ;PUSH Bytes
SRP0            57         ;Set Reference Point 0
                           #--- PUSHB_2   11 1      ;PUSH Bytes
CALL            1 11       ;CALL function
                           #--- PUSHB_2   10 10     ;PUSH Bytes
MIRP[min,black] estemw 10  ;Move Indirect Relative Point
                           #--- PUSHB_4   27 10 11 8 ;PUSH Bytes
CALL            8 11 10 27 ;CALL function
                           #--- PUSHB_5   51 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 51 ;CALL function
                           #--- PUSHB_1   51        ;PUSH Bytes
MDAP[rnd]       51         ;Move Direct Absolute Point
                           #--- PUSHB_5   27 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 27 ;CALL function
                           #--- PUSHB_1   10        ;PUSH Bytes
SRP0            10         ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   61 1      ;PUSH Bytes
CALL            1 61       ;CALL function
                           #--- PUSHB_2   51 57     ;PUSH Bytes
SRP1            57         ;Set Reference Point 1
SRP2            51         ;Set Reference Point 2
                           #--- PUSHB_5   19 24 30 36 22 ;PUSH Bytes
                           #--- DEPTH     #5        ;DEPTH of the stack
SLOOP           5          ;Set LOOP variable
IP              22 36 30 24 19 ;Interpolate Point
                           #--- PUSHB_1   11        ;PUSH Bytes
SRP1            11         ;Set Reference Point 1
                           #--- PUSHB_2   18 37     ;PUSH Bytes
IP              37         ;Interpolate Point
IP              18         ;Interpolate Point
                           #--- PUSHB_2   10 27     ;PUSH Bytes
SRP1            27         ;Set Reference Point 1
SRP2            10         ;Set Reference Point 2
                           #--- PUSHB_3   14 17 38  ;PUSH Bytes
IP              38         ;Interpolate Point
IP              17         ;Interpolate Point
IP              14         ;Interpolate Point
                           #--- PUSHB_1   1         ;PUSH Bytes
SRP1            1          ;Set Reference Point 1
                           #--- PUSHB_2   41 44     ;PUSH Bytes
IP              44         ;Interpolate Point
IP              41         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   54 48     ;PUSH Bytes
SRP1            48         ;Set Reference Point 1
SRP2            54         ;Set Reference Point 2
                           #--- PUSHB_2   33 27     ;PUSH Bytes
IP              27         ;Interpolate Point
IP              33         ;Interpolate Point
                           #--- PUSHB_1   24        ;PUSH Bytes
SRP1            24         ;Set Reference Point 1
                           #--- PUSHB_3   14 22 18  ;PUSH Bytes
IP              18         ;Interpolate Point
IP              22         ;Interpolate Point
IP              14         ;Interpolate Point
                           #--- PUSHB_2   44 5      ;PUSH Bytes
SRP1            5          ;Set Reference Point 1
SRP2            44         ;Set Reference Point 2
                           #--- PUSHB_4   17 19 37 41 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              41 37 19 17 ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E10.descless': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_2   19 6      ;PUSH Bytes
MIRP[min,black] estemtc 19 ;Move Indirect Relative Point
                           #--- PUSHB_3   35 4 0    ;PUSH Bytes
CALL            0 4 35     ;CALL function
                           #--- PUSHB_3   29 4 0    ;PUSH Bytes
CALL            0 4 29     ;CALL function
                           #--- PUSHB_2   42 6      ;PUSH Bytes
MIRP[min,black] estemtc 42 ;Move Indirect Relative Point
                           #--- PUSHB_3   32 3 0    ;PUSH Bytes
CALL            0 3 32     ;CALL function
                           #--- PUSHB_2   39 6      ;PUSH Bytes
MIRP[min,black] estemtc 39 ;Move Indirect Relative Point
                           #--- PUSHB_5   6 52 0 32 13 ;PUSH Bytes
CALL            13 32 0 52 6 ;CALL function
                           #--- PUSHB_2   6 7       ;PUSH Bytes
MIRP[min,black] cvt_7 6    ;Move Indirect Relative Point
                           #--- PUSHB_5   12 58 0 32 13 ;PUSH Bytes
CALL            13 32 0 58 12 ;CALL function
                           #--- PUSHB_2   12 7      ;PUSH Bytes
MIRP[min,black] cvt_7 12   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   64        ;PUSH Bytes
MDAP[rnd]       64         ;Move Direct Absolute Point
                           #--- PUSHB_1   9         ;PUSH Bytes
MDRP[rp0,rnd,white] 9          ;Move Direct Relative Point
                           #--- PUSHB_5   61 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 61 ;CALL function
                           #--- PUSHB_1   61        ;PUSH Bytes
SRP0            61         ;Set Reference Point 0
                           #--- PUSHB_2   55 1      ;PUSH Bytes
CALL            1 55       ;CALL function
                           #--- PUSHB_2   15 10     ;PUSH Bytes
MIRP[min,black] estemw 15  ;Move Indirect Relative Point
                           #--- PUSHB_1   15        ;PUSH Bytes
SRP0            15         ;Set Reference Point 0
                           #--- PUSHB_2   22 1      ;PUSH Bytes
CALL            1 22       ;CALL function
                           #--- PUSHB_2   49 10     ;PUSH Bytes
MIRP[min,black] estemw 49  ;Move Indirect Relative Point
                           #--- PUSHB_2   65 1      ;PUSH Bytes
CALL            1 65       ;CALL function
                           #--- PUSHB_2   55 61     ;PUSH Bytes
SRP1            61         ;Set Reference Point 1
SRP2            55         ;Set Reference Point 2
                           #--- PUSHB_4   3 6 12 45 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              45 12 6 3  ;Interpolate Point
                           #--- PUSHB_1   15        ;PUSH Bytes
SRP1            15         ;Set Reference Point 1
                           #--- PUSHB_2   29 42     ;PUSH Bytes
IP              42         ;Interpolate Point
IP              29         ;Interpolate Point
                           #--- PUSHB_1   22        ;PUSH Bytes
SRP2            22         ;Set Reference Point 2
                           #--- PUSHB_1   0         ;PUSH Bytes
IP              0          ;Interpolate Point
                           #--- PUSHB_1   49        ;PUSH Bytes
SRP1            49         ;Set Reference Point 1
                           #--- PUSHB_2   32 39     ;PUSH Bytes
IP              39         ;Interpolate Point
IP              32         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   52 6      ;PUSH Bytes
SRP1            6          ;Set Reference Point 1
SRP2            52         ;Set Reference Point 2
                           #--- PUSHB_2   4 16      ;PUSH Bytes
IP              16         ;Interpolate Point
IP              4          ;Interpolate Point
                           #--- PUSHB_1   58        ;PUSH Bytes
SRP1            58         ;Set Reference Point 1
                           #--- PUSHB_4   15 9 55 61 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              61 55 9 15 ;Interpolate Point
                           #--- PUSHB_2   39 12     ;PUSH Bytes
SRP1            12         ;Set Reference Point 1
SRP2            39         ;Set Reference Point 2
                           #--- PUSHB_1   26        ;PUSH Bytes
IP              26         ;Interpolate Point
                           #--- PUSHB_1   42        ;PUSH Bytes
SRP1            42         ;Set Reference Point 1
                           #--- PUSHB_2   36 45     ;PUSH Bytes
IP              45         ;Interpolate Point
IP              36         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E12': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   27 1 0    ;PUSH Bytes
CALL            0 1 27     ;CALL function
                           #--- PUSHB_1   44        ;PUSH Bytes
SHP[rp1]        44         ;SHift Point using reference point
                           #--- PUSHB_3   49 1 0    ;PUSH Bytes
CALL            0 1 49     ;CALL function
                           #--- PUSHB_2   68 8      ;PUSH Bytes
MIRP[min,black] cvt_8 68   ;Move Indirect Relative Point
                           #--- PUSHB_3   42 4 0    ;PUSH Bytes
CALL            0 4 42     ;CALL function
                           #--- PUSHB_2   35 37     ;PUSH Bytes
SHP[rp1]        37         ;SHift Point using reference point
SHP[rp1]        35         ;SHift Point using reference point
                           #--- PUSHB_5   14 56 49 35 13 ;PUSH Bytes
CALL            13 35 49 56 14 ;CALL function
                           #--- PUSHB_2   14 8      ;PUSH Bytes
MIRP[min,black] cvt_8 14   ;Move Indirect Relative Point
                           #--- PUSHB_5   20 62 49 35 13 ;PUSH Bytes
CALL            13 35 49 62 20 ;CALL function
                           #--- PUSHB_2   20 8      ;PUSH Bytes
MIRP[min,black] cvt_8 20   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   80        ;PUSH Bytes
MDAP[rnd]       80         ;Move Direct Absolute Point
                           #--- PUSHB_1   33        ;PUSH Bytes
MDRP[rp0,rnd,white] 33         ;Move Direct Relative Point
                           #--- PUSHB_2   6 10      ;PUSH Bytes
MIRP[min,black] estemw 6   ;Move Indirect Relative Point
                           #--- PUSHB_1   6         ;PUSH Bytes
SRP0            6          ;Set Reference Point 0
                           #--- PUSHB_2   17 1      ;PUSH Bytes
CALL            1 17       ;CALL function
                           #--- PUSHB_5   65 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 65 ;CALL function
                           #--- PUSHB_1   65        ;PUSH Bytes
SRP0            65         ;Set Reference Point 0
                           #--- PUSHB_2   59 1      ;PUSH Bytes
CALL            1 59       ;CALL function
                           #--- PUSHB_5   23 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 23 ;CALL function
                           #--- PUSHB_1   23        ;PUSH Bytes
SRP0            23         ;Set Reference Point 0
                           #--- PUSHB_1   77        ;PUSH Bytes
DUP             77         ;DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
SRP1            &_DUP_2    ;Set Reference Point 1
                           #--- PUSHB_5   52 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 52 ;CALL function
                           #--- PUSHB_1   52        ;PUSH Bytes
MDAP[rnd]       52         ;Move Direct Absolute Point
                           #--- PUSHB_5   77 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 77 ;CALL function
                           #--- PUSHB_1   23        ;PUSH Bytes
SRP0            23         ;Set Reference Point 0
                           #--- PUSHB_2   55 1      ;PUSH Bytes
CALL            1 55       ;CALL function
                           #--- PUSHB_2   40 10     ;PUSH Bytes
MIRP[min,black] estemw 40  ;Move Indirect Relative Point
                           #--- PUSHB_1   40        ;PUSH Bytes
SRP0            40         ;Set Reference Point 0
                           #--- PUSHB_2   41 1      ;PUSH Bytes
CALL            1 41       ;CALL function
                           #--- PUSHB_2   44 10     ;PUSH Bytes
MIRP[min,black] estemw 44  ;Move Indirect Relative Point
                           #--- PUSHB_2   81 1      ;PUSH Bytes
CALL            1 81       ;CALL function
                           #--- PUSHB_1   54        ;PUSH Bytes
SMD             54         ;Set Minimum Distance
                           #--- PUSHB_2   31 30     ;PUSH Bytes
SDPVTL[orthog]  30 31      ;Set Dual Projection Vector To Line
                           #--- PUSHB_1   31        ;PUSH Bytes
MDAP[no-rnd]    31         ;Move Direct Absolute Point
                           #--- PUSHB_1   30        ;PUSH Bytes
MDRP[grey]      30         ;Move Direct Relative Point
                           #--- PUSHB_2   8 21      ;PUSH Bytes
MIRP[rp0,min,black] cvt_21 8   ;Move Indirect Relative Point
                           #--- PUSHB_1   9         ;PUSH Bytes
MDRP[grey]      9          ;Move Direct Relative Point
SPVTCA[x-axis]             ;Set Projection Vector To Coordinate Axis
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_4   8 9 30 31 ;PUSH Bytes
MDAP[no-rnd]    31         ;Move Direct Absolute Point
MDAP[no-rnd]    30         ;Move Direct Absolute Point
MDAP[no-rnd]    9          ;Move Direct Absolute Point
MDAP[no-rnd]    8          ;Move Direct Absolute Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_4   8 9 30 31 ;PUSH Bytes
MDAP[no-rnd]    31         ;Move Direct Absolute Point
MDAP[no-rnd]    30         ;Move Direct Absolute Point
MDAP[no-rnd]    9          ;Move Direct Absolute Point
MDAP[no-rnd]    8          ;Move Direct Absolute Point
                           #--- PUSHB_1   64        ;PUSH Bytes
SMD             64         ;Set Minimum Distance
                           #--- PUSHB_2   6 33      ;PUSH Bytes
SRP1            33         ;Set Reference Point 1
SRP2            6          ;Set Reference Point 2
                           #--- PUSHB_2   27 28     ;PUSH Bytes
IP              28         ;Interpolate Point
IP              27         ;Interpolate Point
                           #--- PUSHB_1   17        ;PUSH Bytes
SRP1            17         ;Set Reference Point 1
                           #--- PUSHB_3   4 11 35   ;PUSH Bytes
IP              35         ;Interpolate Point
IP              11         ;Interpolate Point
IP              4          ;Interpolate Point
                           #--- PUSHB_1   65        ;PUSH Bytes
SRP2            65         ;Set Reference Point 2
                           #--- PUSHB_1   26        ;PUSH Bytes
IP              26         ;Interpolate Point
                           #--- PUSHB_1   59        ;PUSH Bytes
SRP1            59         ;Set Reference Point 1
                           #--- PUSHB_4   3 20 36 14 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              14 36 20 3 ;Interpolate Point
                           #--- PUSHB_2   23 52     ;PUSH Bytes
SRP1            52         ;Set Reference Point 1
SRP2            23         ;Set Reference Point 2
                           #--- PUSHB_1   2         ;PUSH Bytes
IP              2          ;Interpolate Point
                           #--- PUSHB_1   77        ;PUSH Bytes
SRP1            77         ;Set Reference Point 1
                           #--- PUSHB_1   37        ;PUSH Bytes
IP              37         ;Interpolate Point
                           #--- PUSHB_2   40 55     ;PUSH Bytes
SRP1            55         ;Set Reference Point 1
SRP2            40         ;Set Reference Point 2
                           #--- PUSHB_4   49 68 71 74 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              74 71 68 49 ;Interpolate Point
                           #--- PUSHB_1   41        ;PUSH Bytes
SRP1            41         ;Set Reference Point 1
                           #--- PUSHB_1   46        ;PUSH Bytes
IP              46         ;Interpolate Point
                           #--- PUSHB_1   44        ;PUSH Bytes
SRP2            44         ;Set Reference Point 2
                           #--- PUSHB_1   45        ;PUSH Bytes
IP              45         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   14 68     ;PUSH Bytes
SRP1            68         ;Set Reference Point 1
SRP2            14         ;Set Reference Point 2
                           #--- PUSHB_5   11 41 46 52 74 ;PUSH Bytes
                           #--- DEPTH     #5        ;DEPTH of the stack
SLOOP           5          ;Set LOOP variable
IP              74 52 46 41 11 ;Interpolate Point
                           #--- PUSHB_1   56        ;PUSH Bytes
SRP1            56         ;Set Reference Point 1
                           #--- PUSHB_2   40 55     ;PUSH Bytes
IP              55         ;Interpolate Point
IP              40         ;Interpolate Point
                           #--- PUSHB_1   62        ;PUSH Bytes
SRP2            62         ;Set Reference Point 2
                           #--- PUSHB_4   6 23 33 17 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              17 33 23 6 ;Interpolate Point
                           #--- PUSHB_2   42 20     ;PUSH Bytes
SRP1            20         ;Set Reference Point 1
SRP2            42         ;Set Reference Point 2
                           #--- PUSHB_4   3 4 2 36  ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              36 2 4 3   ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E13': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_3   21 1 0    ;PUSH Bytes
CALL            0 1 21     ;CALL function
                           #--- PUSHB_1   46        ;PUSH Bytes
SHP[rp1]        46         ;SHift Point using reference point
                           #--- PUSHB_2   50 8      ;PUSH Bytes
MIRP[min,black] cvt_8 50   ;Move Indirect Relative Point
                           #--- PUSHB_1   62        ;PUSH Bytes
SHP[rp2]        62         ;SHift Point using reference point
                           #--- PUSHB_3   38 4 0    ;PUSH Bytes
CALL            0 4 38     ;CALL function
                           #--- PUSHB_3   31 4 0    ;PUSH Bytes
CALL            0 4 31     ;CALL function
                           #--- PUSHB_2   5 6       ;PUSH Bytes
MIRP[min,black] estemtc 5  ;Move Indirect Relative Point
                           #--- PUSHB_5   56 15 21 31 13 ;PUSH Bytes
CALL            13 31 21 15 56 ;CALL function
                           #--- PUSHB_2   56 8      ;PUSH Bytes
MIRP[min,black] cvt_8 56   ;Move Indirect Relative Point
                           #--- PUSHB_1   68        ;PUSH Bytes
SHP[rp2]        68         ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   74        ;PUSH Bytes
MDAP[rnd]       74         ;Move Direct Absolute Point
                           #--- PUSHB_1   25        ;PUSH Bytes
MDRP[rp0,rnd,white] 25         ;Move Direct Relative Point
                           #--- PUSHB_2   13 10     ;PUSH Bytes
MIRP[min,black] estemw 13  ;Move Indirect Relative Point
                           #--- PUSHB_1   59        ;PUSH Bytes
SHP[rp2]        59         ;SHift Point using reference point
                           #--- PUSHB_1   13        ;PUSH Bytes
SRP0            13         ;Set Reference Point 0
                           #--- PUSHB_2   53 1      ;PUSH Bytes
CALL            1 53       ;CALL function
                           #--- PUSHB_5   18 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 18 ;CALL function
                           #--- PUSHB_1   18        ;PUSH Bytes
SRP0            18         ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_2   36 10     ;PUSH Bytes
MIRP[min,black] estemw 36  ;Move Indirect Relative Point
                           #--- PUSHB_1   36        ;PUSH Bytes
SRP0            36         ;Set Reference Point 0
                           #--- PUSHB_2   37 1      ;PUSH Bytes
CALL            1 37       ;CALL function
                           #--- PUSHB_2   40 10     ;PUSH Bytes
MIRP[min,black] estemw 40  ;Move Indirect Relative Point
                           #--- PUSHB_1   40        ;PUSH Bytes
SRP0            40         ;Set Reference Point 0
                           #--- PUSHB_2   65 1      ;PUSH Bytes
CALL            1 65       ;CALL function
                           #--- PUSHB_5   43 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 43 ;CALL function
                           #--- PUSHB_2   75 1      ;PUSH Bytes
CALL            1 75       ;CALL function
                           #--- PUSHB_2   13 25     ;PUSH Bytes
SRP1            25         ;Set Reference Point 1
SRP2            13         ;Set Reference Point 2
                           #--- PUSHB_2   8 27      ;PUSH Bytes
IP              27         ;Interpolate Point
IP              8          ;Interpolate Point
                           #--- PUSHB_1   53        ;PUSH Bytes
SRP1            53         ;Set Reference Point 1
                           #--- PUSHB_5   9 15 21 50 56 ;PUSH Bytes
                           #--- DEPTH     #5        ;DEPTH of the stack
SLOOP           5          ;Set LOOP variable
IP              56 50 21 15 9 ;Interpolate Point
                           #--- PUSHB_1   18        ;PUSH Bytes
SRP2            18         ;Set Reference Point 2
                           #--- PUSHB_2   5 31      ;PUSH Bytes
IP              31         ;Interpolate Point
IP              5          ;Interpolate Point
                           #--- PUSHB_2   36 1      ;PUSH Bytes
SRP1            1          ;Set Reference Point 1
SRP2            36         ;Set Reference Point 2
                           #--- PUSHB_1   0         ;PUSH Bytes
IP              0          ;Interpolate Point
                           #--- PUSHB_1   37        ;PUSH Bytes
SRP1            37         ;Set Reference Point 1
                           #--- PUSHB_1   49        ;PUSH Bytes
IP              49         ;Interpolate Point
                           #--- PUSHB_1   40        ;PUSH Bytes
SRP2            40         ;Set Reference Point 2
                           #--- PUSHB_4   46 62 68 71 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              71 68 62 46 ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   56 50     ;PUSH Bytes
SRP1            50         ;Set Reference Point 1
SRP2            56         ;Set Reference Point 2
                           #--- PUSHB_6   18 43 49 36 65 71 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              71 65 36 49 43 18 ;Interpolate Point
                           #--- PUSHB_1   15        ;PUSH Bytes
SRP1            15         ;Set Reference Point 1
                           #--- PUSHB_3   13 37 40  ;PUSH Bytes
IP              40         ;Interpolate Point
IP              37         ;Interpolate Point
IP              13         ;Interpolate Point
                           #--- PUSHB_1   5         ;PUSH Bytes
SRP2            5          ;Set Reference Point 2
                           #--- PUSHB_3   10 27 28  ;PUSH Bytes
IP              28         ;Interpolate Point
IP              27         ;Interpolate Point
IP              10         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E14': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   29 1 0    ;PUSH Bytes
CALL            0 1 29     ;CALL function
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_3   38 4 0    ;PUSH Bytes
CALL            0 4 38     ;CALL function
                           #--- PUSHB_2   5 6       ;PUSH Bytes
MIRP[min,black] estemtc 5  ;Move Indirect Relative Point
                           #--- PUSHB_5   16 42 29 38 13 ;PUSH Bytes
CALL            13 38 29 42 16 ;CALL function
                           #--- PUSHB_2   16 8      ;PUSH Bytes
MIRP[min,black] cvt_8 16   ;Move Indirect Relative Point
                           #--- PUSHB_5   22 48 29 38 13 ;PUSH Bytes
CALL            13 38 29 48 22 ;CALL function
                           #--- PUSHB_2   22 8      ;PUSH Bytes
MIRP[min,black] cvt_8 22   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   54        ;PUSH Bytes
MDAP[rnd]       54         ;Move Direct Absolute Point
                           #--- PUSHB_1   35        ;PUSH Bytes
MDRP[rp0,rnd,white] 35         ;Move Direct Relative Point
                           #--- PUSHB_2   8 10      ;PUSH Bytes
MIRP[min,black] estemw 8   ;Move Indirect Relative Point
                           #--- PUSHB_1   8         ;PUSH Bytes
SRP0            8          ;Set Reference Point 0
                           #--- PUSHB_2   19 1      ;PUSH Bytes
CALL            1 19       ;CALL function
                           #--- PUSHB_5   51 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 51 ;CALL function
                           #--- PUSHB_1   51        ;PUSH Bytes
SRP0            51         ;Set Reference Point 0
                           #--- PUSHB_2   45 1      ;PUSH Bytes
CALL            1 45       ;CALL function
                           #--- PUSHB_5   25 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 25 ;CALL function
                           #--- PUSHB_1   25        ;PUSH Bytes
SRP0            25         ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   55 1      ;PUSH Bytes
CALL            1 55       ;CALL function
                           #--- PUSHB_1   54        ;PUSH Bytes
SMD             54         ;Set Minimum Distance
                           #--- PUSHB_2   33 32     ;PUSH Bytes
SDPVTL[orthog]  32 33      ;Set Dual Projection Vector To Line
                           #--- PUSHB_1   33        ;PUSH Bytes
MDAP[no-rnd]    33         ;Move Direct Absolute Point
                           #--- PUSHB_1   32        ;PUSH Bytes
MDRP[grey]      32         ;Move Direct Relative Point
                           #--- PUSHB_2   10 21     ;PUSH Bytes
MIRP[rp0,min,black] cvt_21 10  ;Move Indirect Relative Point
                           #--- PUSHB_1   11        ;PUSH Bytes
MDRP[grey]      11         ;Move Direct Relative Point
SPVTCA[x-axis]             ;Set Projection Vector To Coordinate Axis
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_4   10 11 32 33 ;PUSH Bytes
MDAP[no-rnd]    33         ;Move Direct Absolute Point
MDAP[no-rnd]    32         ;Move Direct Absolute Point
MDAP[no-rnd]    11         ;Move Direct Absolute Point
MDAP[no-rnd]    10         ;Move Direct Absolute Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_4   10 11 32 33 ;PUSH Bytes
MDAP[no-rnd]    33         ;Move Direct Absolute Point
MDAP[no-rnd]    32         ;Move Direct Absolute Point
MDAP[no-rnd]    11         ;Move Direct Absolute Point
MDAP[no-rnd]    10         ;Move Direct Absolute Point
                           #--- PUSHB_1   64        ;PUSH Bytes
SMD             64         ;Set Minimum Distance
                           #--- PUSHB_2   8 35      ;PUSH Bytes
SRP1            35         ;Set Reference Point 1
SRP2            8          ;Set Reference Point 2
                           #--- PUSHB_2   29 30     ;PUSH Bytes
IP              30         ;Interpolate Point
IP              29         ;Interpolate Point
                           #--- PUSHB_1   19        ;PUSH Bytes
SRP1            19         ;Set Reference Point 1
                           #--- PUSHB_2   13 28     ;PUSH Bytes
IP              28         ;Interpolate Point
IP              13         ;Interpolate Point
                           #--- PUSHB_2   45 51     ;PUSH Bytes
SRP1            51         ;Set Reference Point 1
SRP2            45         ;Set Reference Point 2
                           #--- PUSHB_4   5 22 38 16 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              16 38 22 5 ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   16 29     ;PUSH Bytes
SRP1            29         ;Set Reference Point 1
SRP2            16         ;Set Reference Point 2
                           #--- PUSHB_1   13        ;PUSH Bytes
IP              13         ;Interpolate Point
                           #--- PUSHB_2   48 42     ;PUSH Bytes
SRP1            42         ;Set Reference Point 1
SRP2            48         ;Set Reference Point 2
                           #--- PUSHB_3   25 35 19  ;PUSH Bytes
IP              19         ;Interpolate Point
IP              35         ;Interpolate Point
IP              25         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E15': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   29 1 0    ;PUSH Bytes
CALL            0 1 29     ;CALL function
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_3   37 4 0    ;PUSH Bytes
CALL            0 4 37     ;CALL function
                           #--- PUSHB_1   39        ;PUSH Bytes
SHP[rp1]        39         ;SHift Point using reference point
                           #--- PUSHB_5   16 42 29 37 13 ;PUSH Bytes
CALL            13 37 29 42 16 ;CALL function
                           #--- PUSHB_2   16 8      ;PUSH Bytes
MIRP[min,black] cvt_8 16   ;Move Indirect Relative Point
                           #--- PUSHB_5   22 48 29 37 13 ;PUSH Bytes
CALL            13 37 29 48 22 ;CALL function
                           #--- PUSHB_2   22 8      ;PUSH Bytes
MIRP[min,black] cvt_8 22   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   54        ;PUSH Bytes
MDAP[rnd]       54         ;Move Direct Absolute Point
                           #--- PUSHB_1   35        ;PUSH Bytes
MDRP[rp0,rnd,white] 35         ;Move Direct Relative Point
                           #--- PUSHB_2   8 10      ;PUSH Bytes
MIRP[min,black] estemw 8   ;Move Indirect Relative Point
                           #--- PUSHB_1   8         ;PUSH Bytes
SRP0            8          ;Set Reference Point 0
                           #--- PUSHB_2   19 1      ;PUSH Bytes
CALL            1 19       ;CALL function
                           #--- PUSHB_5   51 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 51 ;CALL function
                           #--- PUSHB_1   51        ;PUSH Bytes
SRP0            51         ;Set Reference Point 0
                           #--- PUSHB_2   45 1      ;PUSH Bytes
CALL            1 45       ;CALL function
                           #--- PUSHB_5   25 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 25 ;CALL function
                           #--- PUSHB_1   25        ;PUSH Bytes
SRP0            25         ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   55 1      ;PUSH Bytes
CALL            1 55       ;CALL function
                           #--- PUSHB_1   54        ;PUSH Bytes
SMD             54         ;Set Minimum Distance
                           #--- PUSHB_2   33 32     ;PUSH Bytes
SDPVTL[orthog]  32 33      ;Set Dual Projection Vector To Line
                           #--- PUSHB_1   33        ;PUSH Bytes
MDAP[no-rnd]    33         ;Move Direct Absolute Point
                           #--- PUSHB_1   32        ;PUSH Bytes
MDRP[grey]      32         ;Move Direct Relative Point
                           #--- PUSHB_2   10 21     ;PUSH Bytes
MIRP[rp0,min,black] cvt_21 10  ;Move Indirect Relative Point
                           #--- PUSHB_1   11        ;PUSH Bytes
MDRP[grey]      11         ;Move Direct Relative Point
SPVTCA[x-axis]             ;Set Projection Vector To Coordinate Axis
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_4   10 11 32 33 ;PUSH Bytes
MDAP[no-rnd]    33         ;Move Direct Absolute Point
MDAP[no-rnd]    32         ;Move Direct Absolute Point
MDAP[no-rnd]    11         ;Move Direct Absolute Point
MDAP[no-rnd]    10         ;Move Direct Absolute Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_4   10 11 32 33 ;PUSH Bytes
MDAP[no-rnd]    33         ;Move Direct Absolute Point
MDAP[no-rnd]    32         ;Move Direct Absolute Point
MDAP[no-rnd]    11         ;Move Direct Absolute Point
MDAP[no-rnd]    10         ;Move Direct Absolute Point
                           #--- PUSHB_1   64        ;PUSH Bytes
SMD             64         ;Set Minimum Distance
                           #--- PUSHB_2   8 35      ;PUSH Bytes
SRP1            35         ;Set Reference Point 1
SRP2            8          ;Set Reference Point 2
                           #--- PUSHB_2   29 30     ;PUSH Bytes
IP              30         ;Interpolate Point
IP              29         ;Interpolate Point
                           #--- PUSHB_1   19        ;PUSH Bytes
SRP1            19         ;Set Reference Point 1
                           #--- PUSHB_4   6 13 28 37 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              37 28 13 6 ;Interpolate Point
                           #--- PUSHB_2   45 51     ;PUSH Bytes
SRP1            51         ;Set Reference Point 1
SRP2            45         ;Set Reference Point 2
                           #--- PUSHB_4   5 22 38 16 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              16 38 22 5 ;Interpolate Point
                           #--- PUSHB_1   25        ;PUSH Bytes
SRP1            25         ;Set Reference Point 1
                           #--- PUSHB_2   4 39      ;PUSH Bytes
IP              39         ;Interpolate Point
IP              4          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   16 29     ;PUSH Bytes
SRP1            29         ;Set Reference Point 1
SRP2            16         ;Set Reference Point 2
                           #--- PUSHB_1   13        ;PUSH Bytes
IP              13         ;Interpolate Point
                           #--- PUSHB_2   48 42     ;PUSH Bytes
SRP1            42         ;Set Reference Point 1
SRP2            48         ;Set Reference Point 2
                           #--- PUSHB_4   8 25 35 19 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              19 35 25 8 ;Interpolate Point
                           #--- PUSHB_2   37 22     ;PUSH Bytes
SRP1            22         ;Set Reference Point 1
SRP2            37         ;Set Reference Point 2
                           #--- PUSHB_4   5 6 4 38  ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              38 4 6 5   ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E16': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_3   21 1 0    ;PUSH Bytes
CALL            0 1 21     ;CALL function
                           #--- PUSHB_2   35 8      ;PUSH Bytes
MIRP[min,black] cvt_8 35   ;Move Indirect Relative Point
                           #--- PUSHB_3   31 4 0    ;PUSH Bytes
CALL            0 4 31     ;CALL function
                           #--- PUSHB_2   5 6       ;PUSH Bytes
MIRP[min,black] estemtc 5  ;Move Indirect Relative Point
                           #--- PUSHB_5   41 15 21 31 13 ;PUSH Bytes
CALL            13 31 21 15 41 ;CALL function
                           #--- PUSHB_2   41 8      ;PUSH Bytes
MIRP[min,black] cvt_8 41   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   47        ;PUSH Bytes
MDAP[rnd]       47         ;Move Direct Absolute Point
                           #--- PUSHB_1   25        ;PUSH Bytes
MDRP[rp0,rnd,white] 25         ;Move Direct Relative Point
                           #--- PUSHB_2   13 10     ;PUSH Bytes
MIRP[min,black] estemw 13  ;Move Indirect Relative Point
                           #--- PUSHB_1   44        ;PUSH Bytes
SHP[rp2]        44         ;SHift Point using reference point
                           #--- PUSHB_1   13        ;PUSH Bytes
SRP0            13         ;Set Reference Point 0
                           #--- PUSHB_2   38 1      ;PUSH Bytes
CALL            1 38       ;CALL function
                           #--- PUSHB_5   18 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 18 ;CALL function
                           #--- PUSHB_1   18        ;PUSH Bytes
SRP0            18         ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   48 1      ;PUSH Bytes
CALL            1 48       ;CALL function
                           #--- PUSHB_2   13 25     ;PUSH Bytes
SRP1            25         ;Set Reference Point 1
SRP2            13         ;Set Reference Point 2
                           #--- PUSHB_2   8 27      ;PUSH Bytes
IP              27         ;Interpolate Point
IP              8          ;Interpolate Point
                           #--- PUSHB_1   38        ;PUSH Bytes
SRP1            38         ;Set Reference Point 1
                           #--- PUSHB_5   9 15 21 35 41 ;PUSH Bytes
                           #--- DEPTH     #5        ;DEPTH of the stack
SLOOP           5          ;Set LOOP variable
IP              41 35 21 15 9 ;Interpolate Point
                           #--- PUSHB_1   18        ;PUSH Bytes
SRP2            18         ;Set Reference Point 2
                           #--- PUSHB_2   5 31      ;PUSH Bytes
IP              31         ;Interpolate Point
IP              5          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   41 35     ;PUSH Bytes
SRP1            35         ;Set Reference Point 1
SRP2            41         ;Set Reference Point 2
                           #--- PUSHB_1   18        ;PUSH Bytes
IP              18         ;Interpolate Point
                           #--- PUSHB_1   15        ;PUSH Bytes
SRP1            15         ;Set Reference Point 1
                           #--- PUSHB_1   13        ;PUSH Bytes
IP              13         ;Interpolate Point
                           #--- PUSHB_1   5         ;PUSH Bytes
SRP2            5          ;Set Reference Point 2
                           #--- PUSHB_3   10 27 28  ;PUSH Bytes
IP              28         ;Interpolate Point
IP              27         ;Interpolate Point
IP              10         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E17': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   9 1 0     ;PUSH Bytes
CALL            0 1 9      ;CALL function
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_3   26 4 0    ;PUSH Bytes
CALL            0 4 26     ;CALL function
                           #--- PUSHB_1   18        ;PUSH Bytes
SHP[rp1]        18         ;SHift Point using reference point
                           #--- PUSHB_2   5 6       ;PUSH Bytes
MIRP[min,black] estemtc 5  ;Move Indirect Relative Point
                           #--- PUSHB_3   26 4 0    ;PUSH Bytes
CALL            0 4 26     ;CALL function
                           #--- PUSHB_2   36 8      ;PUSH Bytes
MIRP[min,black] cvt_8 36   ;Move Indirect Relative Point
                           #--- PUSHB_5   30 12 9 26 13 ;PUSH Bytes
CALL            13 26 9 12 30 ;CALL function
                           #--- PUSHB_2   30 8      ;PUSH Bytes
MIRP[min,black] cvt_8 30   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   42        ;PUSH Bytes
MDAP[rnd]       42         ;Move Direct Absolute Point
                           #--- PUSHB_1   15        ;PUSH Bytes
MDRP[rp0,rnd,white] 15         ;Move Direct Relative Point
                           #--- PUSHB_5   39 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 39 ;CALL function
                           #--- PUSHB_1   39        ;PUSH Bytes
SRP0            39         ;Set Reference Point 0
                           #--- PUSHB_2   33 1      ;PUSH Bytes
CALL            1 33       ;CALL function
                           #--- PUSHB_1   9         ;PUSH Bytes
SHP[rp2]        9          ;SHift Point using reference point
                           #--- PUSHB_2   21 10     ;PUSH Bytes
MIRP[min,black] estemw 21  ;Move Indirect Relative Point
                           #--- PUSHB_1   8         ;PUSH Bytes
SHP[rp2]        8          ;SHift Point using reference point
                           #--- PUSHB_1   21        ;PUSH Bytes
SRP0            21         ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   43 1      ;PUSH Bytes
CALL            1 43       ;CALL function
                           #--- PUSHB_2   33 39     ;PUSH Bytes
SRP1            39         ;Set Reference Point 1
SRP2            33         ;Set Reference Point 2
                           #--- PUSHB_2   12 18     ;PUSH Bytes
IP              18         ;Interpolate Point
IP              12         ;Interpolate Point
                           #--- PUSHB_2   1 21      ;PUSH Bytes
SRP1            21         ;Set Reference Point 1
SRP2            1          ;Set Reference Point 2
                           #--- PUSHB_1   26        ;PUSH Bytes
IP              26         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   12 9      ;PUSH Bytes
SRP1            9          ;Set Reference Point 1
SRP2            12         ;Set Reference Point 2
                           #--- PUSHB_1   22        ;PUSH Bytes
IP              22         ;Interpolate Point
                           #--- PUSHB_1   30        ;PUSH Bytes
SRP1            30         ;Set Reference Point 1
                           #--- PUSHB_1   10        ;PUSH Bytes
IP              10         ;Interpolate Point
                           #--- PUSHB_2   36 5      ;PUSH Bytes
SRP1            5          ;Set Reference Point 1
SRP2            36         ;Set Reference Point 2
                           #--- PUSHB_3   15 33 39  ;PUSH Bytes
IP              39         ;Interpolate Point
IP              33         ;Interpolate Point
IP              15         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E18': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_2   4 9       ;PUSH Bytes
MIRP[min,black] estemt 4   ;Move Indirect Relative Point
                           #--- PUSHB_3   4 1 10    ;PUSH Bytes
CALL            10 1 4     ;CALL function
                           #--- PUSHB_4   64 4 2 9  ;PUSH Bytes
CALL            9 2 4 64   ;CALL function
                           #--- PUSHB_3   18 4 0    ;PUSH Bytes
CALL            0 4 18     ;CALL function
                           #--- PUSHB_3   12 4 0    ;PUSH Bytes
CALL            0 4 12     ;CALL function
                           #--- PUSHB_2   25 6      ;PUSH Bytes
MIRP[min,black] estemtc 25 ;Move Indirect Relative Point
                           #--- PUSHB_3   15 3 0    ;PUSH Bytes
CALL            0 3 15     ;CALL function
                           #--- PUSHB_2   22 6      ;PUSH Bytes
MIRP[min,black] estemtc 22 ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   32        ;PUSH Bytes
MDAP[rnd]       32         ;Move Direct Absolute Point
                           #--- PUSHB_1   1         ;PUSH Bytes
MDRP[rp0,rnd,white] 1          ;Move Direct Relative Point
                           #--- PUSHB_2   4 10      ;PUSH Bytes
MIRP[min,black] estemw 4   ;Move Indirect Relative Point
                           #--- PUSHB_1   4         ;PUSH Bytes
SRP0            4          ;Set Reference Point 0
                           #--- PUSHB_2   5 1       ;PUSH Bytes
CALL            1 5        ;CALL function
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   33 1      ;PUSH Bytes
CALL            1 33       ;CALL function
                           #--- PUSHB_2   4 1       ;PUSH Bytes
SRP1            1          ;Set Reference Point 1
SRP2            4          ;Set Reference Point 2
                           #--- PUSHB_1   28        ;PUSH Bytes
IP              28         ;Interpolate Point
                           #--- PUSHB_1   5         ;PUSH Bytes
SRP1            5          ;Set Reference Point 1
                           #--- PUSHB_2   12 25     ;PUSH Bytes
IP              25         ;Interpolate Point
IP              12         ;Interpolate Point
                           #--- PUSHB_1   0         ;PUSH Bytes
SRP2            0          ;Set Reference Point 2
                           #--- PUSHB_2   15 22     ;PUSH Bytes
IP              22         ;Interpolate Point
IP              15         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   22 4      ;PUSH Bytes
SRP1            4          ;Set Reference Point 1
SRP2            22         ;Set Reference Point 2
                           #--- PUSHB_1   9         ;PUSH Bytes
IP              9          ;Interpolate Point
                           #--- PUSHB_1   25        ;PUSH Bytes
SRP1            25         ;Set Reference Point 1
                           #--- PUSHB_2   19 28     ;PUSH Bytes
IP              28         ;Interpolate Point
IP              19         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E19': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_3   24 1 0    ;PUSH Bytes
CALL            0 1 24     ;CALL function
                           #--- PUSHB_2   40 8      ;PUSH Bytes
MIRP[min,black] cvt_8 40   ;Move Indirect Relative Point
                           #--- PUSHB_3   16 4 0    ;PUSH Bytes
CALL            0 4 16     ;CALL function
                           #--- PUSHB_3   10 4 0    ;PUSH Bytes
CALL            0 4 10     ;CALL function
                           #--- PUSHB_2   34 8      ;PUSH Bytes
MIRP[min,black] cvt_8 34   ;Move Indirect Relative Point
                           #--- PUSHB_5   28 4 24 10 13 ;PUSH Bytes
CALL            13 10 24 4 28 ;CALL function
                           #--- PUSHB_2   28 8      ;PUSH Bytes
MIRP[min,black] cvt_8 28   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   52        ;PUSH Bytes
MDAP[rnd]       52         ;Move Direct Absolute Point
                           #--- PUSHB_1   7         ;PUSH Bytes
MDRP[rp0,rnd,white] 7          ;Move Direct Relative Point
                           #--- PUSHB_5   37 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 37 ;CALL function
                           #--- PUSHB_1   37        ;PUSH Bytes
SRP0            37         ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_1   31        ;PUSH Bytes
SHP[rp2]        31         ;SHift Point using reference point
                           #--- PUSHB_2   14 10     ;PUSH Bytes
MIRP[min,black] estemw 14  ;Move Indirect Relative Point
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP0            14         ;Set Reference Point 0
                           #--- PUSHB_2   15 1      ;PUSH Bytes
CALL            1 15       ;CALL function
                           #--- PUSHB_2   18 10     ;PUSH Bytes
MIRP[min,black] estemw 18  ;Move Indirect Relative Point
                           #--- PUSHB_1   18        ;PUSH Bytes
SRP0            18         ;Set Reference Point 0
                           #--- PUSHB_2   43 1      ;PUSH Bytes
CALL            1 43       ;CALL function
                           #--- PUSHB_5   21 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 21 ;CALL function
                           #--- PUSHB_2   53 1      ;PUSH Bytes
CALL            1 53       ;CALL function
                           #--- PUSHB_2   1 37      ;PUSH Bytes
SRP1            37         ;Set Reference Point 1
SRP2            1          ;Set Reference Point 2
                           #--- PUSHB_4   4 10 28 34 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              34 28 10 4 ;Interpolate Point
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP1            14         ;Set Reference Point 1
                           #--- PUSHB_1   0         ;PUSH Bytes
IP              0          ;Interpolate Point
                           #--- PUSHB_1   15        ;PUSH Bytes
SRP2            15         ;Set Reference Point 2
                           #--- PUSHB_1   27        ;PUSH Bytes
IP              27         ;Interpolate Point
                           #--- PUSHB_1   18        ;PUSH Bytes
SRP1            18         ;Set Reference Point 1
                           #--- PUSHB_4   24 40 46 49 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              49 46 40 24 ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   4 40      ;PUSH Bytes
SRP1            40         ;Set Reference Point 1
SRP2            4          ;Set Reference Point 2
                           #--- PUSHB_6   14 15 18 21 27 46 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              46 27 21 18 15 14 ;Interpolate Point
                           #--- PUSHB_1   28        ;PUSH Bytes
SRP1            28         ;Set Reference Point 1
                           #--- PUSHB_1   2         ;PUSH Bytes
IP              2          ;Interpolate Point
                           #--- PUSHB_1   34        ;PUSH Bytes
SRP2            34         ;Set Reference Point 2
                           #--- PUSHB_1   7         ;PUSH Bytes
IP              7          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E1A': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_2   14 9      ;PUSH Bytes
MIRP[min,black] estemt 14  ;Move Indirect Relative Point
                           #--- PUSHB_3   16 4 0    ;PUSH Bytes
CALL            0 4 16     ;CALL function
                           #--- PUSHB_3   10 4 0    ;PUSH Bytes
CALL            0 4 10     ;CALL function
                           #--- PUSHB_2   24 8      ;PUSH Bytes
MIRP[min,black] cvt_8 24   ;Move Indirect Relative Point
                           #--- PUSHB_5   18 4 1 10 13 ;PUSH Bytes
CALL            13 10 1 4 18 ;CALL function
                           #--- PUSHB_2   18 8      ;PUSH Bytes
MIRP[min,black] cvt_8 18   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   30        ;PUSH Bytes
MDAP[rnd]       30         ;Move Direct Absolute Point
                           #--- PUSHB_1   7         ;PUSH Bytes
MDRP[rp0,rnd,white] 7          ;Move Direct Relative Point
                           #--- PUSHB_5   27 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 27 ;CALL function
                           #--- PUSHB_1   27        ;PUSH Bytes
SRP0            27         ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_1   21        ;PUSH Bytes
SHP[rp2]        21         ;SHift Point using reference point
                           #--- PUSHB_2   14 10     ;PUSH Bytes
MIRP[min,black] estemw 14  ;Move Indirect Relative Point
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP0            14         ;Set Reference Point 0
                           #--- PUSHB_2   15 1      ;PUSH Bytes
CALL            1 15       ;CALL function
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   31 1      ;PUSH Bytes
CALL            1 31       ;CALL function
                           #--- PUSHB_2   1 27      ;PUSH Bytes
SRP1            27         ;Set Reference Point 1
SRP2            1          ;Set Reference Point 2
                           #--- PUSHB_4   4 10 18 24 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              24 18 10 4 ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   18 4      ;PUSH Bytes
SRP1            4          ;Set Reference Point 1
SRP2            18         ;Set Reference Point 2
                           #--- PUSHB_1   2         ;PUSH Bytes
IP              2          ;Interpolate Point
                           #--- PUSHB_1   24        ;PUSH Bytes
SRP1            24         ;Set Reference Point 1
                           #--- PUSHB_1   7         ;PUSH Bytes
IP              7          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E1B': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_2   14 9      ;PUSH Bytes
MIRP[min,black] estemt 14  ;Move Indirect Relative Point
                           #--- PUSHB_3   10 4 0    ;PUSH Bytes
CALL            0 4 10     ;CALL function
                           #--- PUSHB_2   24 8      ;PUSH Bytes
MIRP[min,black] cvt_8 24   ;Move Indirect Relative Point
                           #--- PUSHB_3   10 24 10  ;PUSH Bytes
CALL            10 24 10   ;CALL function
                           #--- PUSHB_4   64 10 16 9 ;PUSH Bytes
CALL            9 16 10 64 ;CALL function
                           #--- PUSHB_5   18 4 1 16 13 ;PUSH Bytes
CALL            13 16 1 4 18 ;CALL function
                           #--- PUSHB_2   18 8      ;PUSH Bytes
MIRP[min,black] cvt_8 18   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   30        ;PUSH Bytes
MDAP[rnd]       30         ;Move Direct Absolute Point
                           #--- PUSHB_1   7         ;PUSH Bytes
MDRP[rp0,rnd,white] 7          ;Move Direct Relative Point
                           #--- PUSHB_5   27 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 27 ;CALL function
                           #--- PUSHB_1   27        ;PUSH Bytes
SRP0            27         ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_1   21        ;PUSH Bytes
SHP[rp2]        21         ;SHift Point using reference point
                           #--- PUSHB_2   14 10     ;PUSH Bytes
MIRP[min,black] estemw 14  ;Move Indirect Relative Point
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP0            14         ;Set Reference Point 0
                           #--- PUSHB_2   15 1      ;PUSH Bytes
CALL            1 15       ;CALL function
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   31 1      ;PUSH Bytes
CALL            1 31       ;CALL function
                           #--- PUSHB_2   1 27      ;PUSH Bytes
SRP1            27         ;Set Reference Point 1
SRP2            1          ;Set Reference Point 2
                           #--- PUSHB_4   4 10 18 24 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              24 18 10 4 ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   18 4      ;PUSH Bytes
SRP1            4          ;Set Reference Point 1
SRP2            18         ;Set Reference Point 2
                           #--- PUSHB_1   2         ;PUSH Bytes
IP              2          ;Interpolate Point
                           #--- PUSHB_1   24        ;PUSH Bytes
SRP1            24         ;Set Reference Point 1
                           #--- PUSHB_1   7         ;PUSH Bytes
IP              7          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E1C': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   4 1 0     ;PUSH Bytes
CALL            0 1 4      ;CALL function
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_3   21 4 0    ;PUSH Bytes
CALL            0 4 21     ;CALL function
                           #--- PUSHB_3   8 4 0     ;PUSH Bytes
CALL            0 4 8      ;CALL function
                           #--- PUSHB_2   29 8      ;PUSH Bytes
MIRP[min,black] cvt_8 29   ;Move Indirect Relative Point
                           #--- PUSHB_5   23 14 4 8 13 ;PUSH Bytes
CALL            13 8 4 14 23 ;CALL function
                           #--- PUSHB_2   23 8      ;PUSH Bytes
MIRP[min,black] cvt_8 23   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   35        ;PUSH Bytes
MDAP[rnd]       35         ;Move Direct Absolute Point
                           #--- PUSHB_1   5         ;PUSH Bytes
MDRP[rp0,rnd,white] 5          ;Move Direct Relative Point
                           #--- PUSHB_2   32 10     ;PUSH Bytes
MIRP[min,black] estemw 32  ;Move Indirect Relative Point
                           #--- PUSHB_1   16        ;PUSH Bytes
SHP[rp2]        16         ;SHift Point using reference point
                           #--- PUSHB_1   32        ;PUSH Bytes
SRP0            32         ;Set Reference Point 0
                           #--- PUSHB_2   26 1      ;PUSH Bytes
CALL            1 26       ;CALL function
                           #--- PUSHB_5   11 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 11 ;CALL function
                           #--- PUSHB_1   11        ;PUSH Bytes
SRP0            11         ;Set Reference Point 0
                           #--- PUSHB_2   20 1      ;PUSH Bytes
CALL            1 20       ;CALL function
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   36 1      ;PUSH Bytes
CALL            1 36       ;CALL function
                           #--- PUSHB_2   32 5      ;PUSH Bytes
SRP1            5          ;Set Reference Point 1
SRP2            32         ;Set Reference Point 2
                           #--- PUSHB_1   3         ;PUSH Bytes
IP              3          ;Interpolate Point
                           #--- PUSHB_1   26        ;PUSH Bytes
SRP1            26         ;Set Reference Point 1
                           #--- PUSHB_2   8 14      ;PUSH Bytes
IP              14         ;Interpolate Point
IP              8          ;Interpolate Point
                           #--- PUSHB_1   11        ;PUSH Bytes
SRP2            11         ;Set Reference Point 2
                           #--- PUSHB_2   2 18      ;PUSH Bytes
IP              18         ;Interpolate Point
IP              2          ;Interpolate Point
                           #--- PUSHB_1   20        ;PUSH Bytes
SRP1            20         ;Set Reference Point 1
                           #--- PUSHB_1   19        ;PUSH Bytes
IP              19         ;Interpolate Point
                           #--- PUSHB_1   0         ;PUSH Bytes
SRP2            0          ;Set Reference Point 2
                           #--- PUSHB_1   1         ;PUSH Bytes
IP              1          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   14 4      ;PUSH Bytes
SRP1            4          ;Set Reference Point 1
SRP2            14         ;Set Reference Point 2
                           #--- PUSHB_4   2 17 18 20 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              20 18 17 2 ;Interpolate Point
                           #--- PUSHB_1   23        ;PUSH Bytes
SRP1            23         ;Set Reference Point 1
                           #--- PUSHB_1   16        ;PUSH Bytes
IP              16         ;Interpolate Point
                           #--- PUSHB_1   29        ;PUSH Bytes
SRP2            29         ;Set Reference Point 2
                           #--- PUSHB_1   11        ;PUSH Bytes
IP              11         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E1D': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   4 1 0     ;PUSH Bytes
CALL            0 1 4      ;CALL function
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_3   8 4 0     ;PUSH Bytes
CALL            0 4 8      ;CALL function
                           #--- PUSHB_2   29 8      ;PUSH Bytes
MIRP[min,black] cvt_8 29   ;Move Indirect Relative Point
                           #--- PUSHB_5   23 14 4 8 13 ;PUSH Bytes
CALL            13 8 4 14 23 ;CALL function
                           #--- PUSHB_2   23 8      ;PUSH Bytes
MIRP[min,black] cvt_8 23   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   35        ;PUSH Bytes
MDAP[rnd]       35         ;Move Direct Absolute Point
                           #--- PUSHB_1   5         ;PUSH Bytes
MDRP[rp0,rnd,white] 5          ;Move Direct Relative Point
                           #--- PUSHB_2   32 10     ;PUSH Bytes
MIRP[min,black] estemw 32  ;Move Indirect Relative Point
                           #--- PUSHB_1   16        ;PUSH Bytes
SHP[rp2]        16         ;SHift Point using reference point
                           #--- PUSHB_1   32        ;PUSH Bytes
SRP0            32         ;Set Reference Point 0
                           #--- PUSHB_2   26 1      ;PUSH Bytes
CALL            1 26       ;CALL function
                           #--- PUSHB_5   11 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 11 ;CALL function
                           #--- PUSHB_1   11        ;PUSH Bytes
SRP0            11         ;Set Reference Point 0
                           #--- PUSHB_2   20 1      ;PUSH Bytes
CALL            1 20       ;CALL function
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   36 1      ;PUSH Bytes
CALL            1 36       ;CALL function
                           #--- PUSHB_2   32 5      ;PUSH Bytes
SRP1            5          ;Set Reference Point 1
SRP2            32         ;Set Reference Point 2
                           #--- PUSHB_1   3         ;PUSH Bytes
IP              3          ;Interpolate Point
                           #--- PUSHB_1   26        ;PUSH Bytes
SRP1            26         ;Set Reference Point 1
                           #--- PUSHB_2   8 14      ;PUSH Bytes
IP              14         ;Interpolate Point
IP              8          ;Interpolate Point
                           #--- PUSHB_1   11        ;PUSH Bytes
SRP2            11         ;Set Reference Point 2
                           #--- PUSHB_2   2 18      ;PUSH Bytes
IP              18         ;Interpolate Point
IP              2          ;Interpolate Point
                           #--- PUSHB_1   20        ;PUSH Bytes
SRP1            20         ;Set Reference Point 1
                           #--- PUSHB_1   19        ;PUSH Bytes
IP              19         ;Interpolate Point
                           #--- PUSHB_1   0         ;PUSH Bytes
SRP2            0          ;Set Reference Point 2
                           #--- PUSHB_1   1         ;PUSH Bytes
IP              1          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   14 4      ;PUSH Bytes
SRP1            4          ;Set Reference Point 1
SRP2            14         ;Set Reference Point 2
                           #--- PUSHB_4   2 17 18 20 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              20 18 17 2 ;Interpolate Point
                           #--- PUSHB_1   23        ;PUSH Bytes
SRP1            23         ;Set Reference Point 1
                           #--- PUSHB_1   16        ;PUSH Bytes
IP              16         ;Interpolate Point
                           #--- PUSHB_1   29        ;PUSH Bytes
SRP2            29         ;Set Reference Point 2
                           #--- PUSHB_1   11        ;PUSH Bytes
IP              11         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E1E': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   4 1 0     ;PUSH Bytes
CALL            0 1 4      ;CALL function
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_3   21 4 0    ;PUSH Bytes
CALL            0 4 21     ;CALL function
                           #--- PUSHB_3   13 4 0    ;PUSH Bytes
CALL            0 4 13     ;CALL function
                           #--- PUSHB_2   29 8      ;PUSH Bytes
MIRP[min,black] cvt_8 29   ;Move Indirect Relative Point
                           #--- PUSHB_3   18 3 0    ;PUSH Bytes
CALL            0 3 18     ;CALL function
                           #--- PUSHB_5   23 7 4 18 13 ;PUSH Bytes
CALL            13 18 4 7 23 ;CALL function
                           #--- PUSHB_2   23 8      ;PUSH Bytes
MIRP[min,black] cvt_8 23   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   35        ;PUSH Bytes
MDAP[rnd]       35         ;Move Direct Absolute Point
                           #--- PUSHB_1   10        ;PUSH Bytes
MDRP[rp0,rnd,white] 10         ;Move Direct Relative Point
                           #--- PUSHB_5   32 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 32 ;CALL function
                           #--- PUSHB_1   32        ;PUSH Bytes
SRP0            32         ;Set Reference Point 0
                           #--- PUSHB_2   4 1       ;PUSH Bytes
CALL            1 4        ;CALL function
                           #--- PUSHB_1   26        ;PUSH Bytes
SHP[rp2]        26         ;SHift Point using reference point
                           #--- PUSHB_2   17 10     ;PUSH Bytes
MIRP[min,black] estemw 17  ;Move Indirect Relative Point
                           #--- PUSHB_1   3         ;PUSH Bytes
SHP[rp2]        3          ;SHift Point using reference point
                           #--- PUSHB_1   17        ;PUSH Bytes
SRP0            17         ;Set Reference Point 0
                           #--- PUSHB_2   18 1      ;PUSH Bytes
CALL            1 18       ;CALL function
                           #--- PUSHB_5   19 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 19 ;CALL function
                           #--- PUSHB_1   19        ;PUSH Bytes
SRP0            19         ;Set Reference Point 0
                           #--- PUSHB_2   20 1      ;PUSH Bytes
CALL            1 20       ;CALL function
                           #--- PUSHB_1   1         ;PUSH Bytes
SHP[rp2]        1          ;SHift Point using reference point
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   36 1      ;PUSH Bytes
CALL            1 36       ;CALL function
                           #--- PUSHB_2   4 32      ;PUSH Bytes
SRP1            32         ;Set Reference Point 1
SRP2            4          ;Set Reference Point 2
                           #--- PUSHB_4   7 13 23 29 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              29 23 13 7 ;Interpolate Point
                           #--- PUSHB_2   19 18     ;PUSH Bytes
SRP1            18         ;Set Reference Point 1
SRP2            19         ;Set Reference Point 2
                           #--- PUSHB_1   2         ;PUSH Bytes
IP              2          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   7 4       ;PUSH Bytes
SRP1            4          ;Set Reference Point 1
SRP2            7          ;Set Reference Point 2
                           #--- PUSHB_3   2 17 20   ;PUSH Bytes
IP              20         ;Interpolate Point
IP              17         ;Interpolate Point
IP              2          ;Interpolate Point
                           #--- PUSHB_1   23        ;PUSH Bytes
SRP1            23         ;Set Reference Point 1
                           #--- PUSHB_1   5         ;PUSH Bytes
IP              5          ;Interpolate Point
                           #--- PUSHB_1   29        ;PUSH Bytes
SRP2            29         ;Set Reference Point 2
                           #--- PUSHB_1   10        ;PUSH Bytes
IP              10         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E1F': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   4 1 0     ;PUSH Bytes
CALL            0 1 4      ;CALL function
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_3   13 4 0    ;PUSH Bytes
CALL            0 4 13     ;CALL function
                           #--- PUSHB_2   29 8      ;PUSH Bytes
MIRP[min,black] cvt_8 29   ;Move Indirect Relative Point
                           #--- PUSHB_3   13 29 10  ;PUSH Bytes
CALL            10 29 13   ;CALL function
                           #--- PUSHB_4   64 13 21 9 ;PUSH Bytes
CALL            9 21 13 64 ;CALL function
                           #--- PUSHB_3   18 3 0    ;PUSH Bytes
CALL            0 3 18     ;CALL function
                           #--- PUSHB_5   23 7 4 18 13 ;PUSH Bytes
CALL            13 18 4 7 23 ;CALL function
                           #--- PUSHB_2   23 8      ;PUSH Bytes
MIRP[min,black] cvt_8 23   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   35        ;PUSH Bytes
MDAP[rnd]       35         ;Move Direct Absolute Point
                           #--- PUSHB_1   10        ;PUSH Bytes
MDRP[rp0,rnd,white] 10         ;Move Direct Relative Point
                           #--- PUSHB_5   32 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 32 ;CALL function
                           #--- PUSHB_1   32        ;PUSH Bytes
SRP0            32         ;Set Reference Point 0
                           #--- PUSHB_2   4 1       ;PUSH Bytes
CALL            1 4        ;CALL function
                           #--- PUSHB_1   26        ;PUSH Bytes
SHP[rp2]        26         ;SHift Point using reference point
                           #--- PUSHB_2   17 10     ;PUSH Bytes
MIRP[min,black] estemw 17  ;Move Indirect Relative Point
                           #--- PUSHB_1   3         ;PUSH Bytes
SHP[rp2]        3          ;SHift Point using reference point
                           #--- PUSHB_1   17        ;PUSH Bytes
SRP0            17         ;Set Reference Point 0
                           #--- PUSHB_2   18 1      ;PUSH Bytes
CALL            1 18       ;CALL function
                           #--- PUSHB_5   19 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 19 ;CALL function
                           #--- PUSHB_1   19        ;PUSH Bytes
SRP0            19         ;Set Reference Point 0
                           #--- PUSHB_2   20 1      ;PUSH Bytes
CALL            1 20       ;CALL function
                           #--- PUSHB_1   1         ;PUSH Bytes
SHP[rp2]        1          ;SHift Point using reference point
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   36 1      ;PUSH Bytes
CALL            1 36       ;CALL function
                           #--- PUSHB_2   4 32      ;PUSH Bytes
SRP1            32         ;Set Reference Point 1
SRP2            4          ;Set Reference Point 2
                           #--- PUSHB_4   7 13 23 29 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              29 23 13 7 ;Interpolate Point
                           #--- PUSHB_2   19 18     ;PUSH Bytes
SRP1            18         ;Set Reference Point 1
SRP2            19         ;Set Reference Point 2
                           #--- PUSHB_1   2         ;PUSH Bytes
IP              2          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   7 4       ;PUSH Bytes
SRP1            4          ;Set Reference Point 1
SRP2            7          ;Set Reference Point 2
                           #--- PUSHB_3   2 17 20   ;PUSH Bytes
IP              20         ;Interpolate Point
IP              17         ;Interpolate Point
IP              2          ;Interpolate Point
                           #--- PUSHB_1   23        ;PUSH Bytes
SRP1            23         ;Set Reference Point 1
                           #--- PUSHB_1   5         ;PUSH Bytes
IP              5          ;Interpolate Point
                           #--- PUSHB_1   29        ;PUSH Bytes
SRP2            29         ;Set Reference Point 2
                           #--- PUSHB_1   10        ;PUSH Bytes
IP              10         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E20': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_3   16 1 0    ;PUSH Bytes
CALL            0 1 16     ;CALL function
                           #--- PUSHB_2   35 8      ;PUSH Bytes
MIRP[min,black] cvt_8 35   ;Move Indirect Relative Point
                           #--- PUSHB_3   31 4 0    ;PUSH Bytes
CALL            0 4 31     ;CALL function
                           #--- PUSHB_2   5 6       ;PUSH Bytes
MIRP[min,black] estemtc 5  ;Move Indirect Relative Point
                           #--- PUSHB_5   41 22 16 31 13 ;PUSH Bytes
CALL            13 31 16 22 41 ;CALL function
                           #--- PUSHB_2   41 8      ;PUSH Bytes
MIRP[min,black] cvt_8 41   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   47        ;PUSH Bytes
MDAP[rnd]       47         ;Move Direct Absolute Point
                           #--- PUSHB_1   19        ;PUSH Bytes
MDRP[rp0,rnd,white] 19         ;Move Direct Relative Point
                           #--- PUSHB_5   44 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 44 ;CALL function
                           #--- PUSHB_1   44        ;PUSH Bytes
SRP0            44         ;Set Reference Point 0
                           #--- PUSHB_2   24 1      ;PUSH Bytes
CALL            1 24       ;CALL function
                           #--- PUSHB_2   12 10     ;PUSH Bytes
MIRP[min,black] estemw 12  ;Move Indirect Relative Point
                           #--- PUSHB_1   12        ;PUSH Bytes
SRP0            12         ;Set Reference Point 0
                           #--- PUSHB_2   38 10     ;PUSH Bytes
MIRP[min,black] estemw 38  ;Move Indirect Relative Point
                           #--- PUSHB_1   38        ;PUSH Bytes
MDAP[rnd]       38         ;Move Direct Absolute Point
                           #--- PUSHB_1   12        ;PUSH Bytes
SRP0            12         ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   48 1      ;PUSH Bytes
CALL            1 48       ;CALL function
                           #--- PUSHB_2   44 19     ;PUSH Bytes
SRP1            19         ;Set Reference Point 1
SRP2            44         ;Set Reference Point 2
                           #--- PUSHB_1   28        ;PUSH Bytes
IP              28         ;Interpolate Point
                           #--- PUSHB_1   24        ;PUSH Bytes
SRP1            24         ;Set Reference Point 1
                           #--- PUSHB_4   16 22 35 41 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              41 35 22 16 ;Interpolate Point
                           #--- PUSHB_2   12 38     ;PUSH Bytes
SRP1            38         ;Set Reference Point 1
SRP2            12         ;Set Reference Point 2
                           #--- PUSHB_2   8 27      ;PUSH Bytes
IP              27         ;Interpolate Point
IP              8          ;Interpolate Point
                           #--- PUSHB_1   1         ;PUSH Bytes
SRP1            1          ;Set Reference Point 1
                           #--- PUSHB_3   5 9 31    ;PUSH Bytes
IP              31         ;Interpolate Point
IP              9          ;Interpolate Point
IP              5          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   41 35     ;PUSH Bytes
SRP1            35         ;Set Reference Point 1
SRP2            41         ;Set Reference Point 2
                           #--- PUSHB_2   13 19     ;PUSH Bytes
IP              19         ;Interpolate Point
IP              13         ;Interpolate Point
                           #--- PUSHB_1   22        ;PUSH Bytes
SRP1            22         ;Set Reference Point 1
                           #--- PUSHB_1   24        ;PUSH Bytes
IP              24         ;Interpolate Point
                           #--- PUSHB_1   5         ;PUSH Bytes
SRP2            5          ;Set Reference Point 2
                           #--- PUSHB_3   12 27 28  ;PUSH Bytes
IP              28         ;Interpolate Point
IP              27         ;Interpolate Point
IP              12         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E21': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_3   5 1 0     ;PUSH Bytes
CALL            0 1 5      ;CALL function
                           #--- PUSHB_2   42 8      ;PUSH Bytes
MIRP[min,black] cvt_8 42   ;Move Indirect Relative Point
                           #--- PUSHB_3   28 4 0    ;PUSH Bytes
CALL            0 4 28     ;CALL function
                           #--- PUSHB_3   22 4 0    ;PUSH Bytes
CALL            0 4 22     ;CALL function
                           #--- PUSHB_2   36 8      ;PUSH Bytes
MIRP[min,black] cvt_8 36   ;Move Indirect Relative Point
                           #--- PUSHB_5   48 11 5 22 13 ;PUSH Bytes
CALL            13 22 5 11 48 ;CALL function
                           #--- PUSHB_2   48 8      ;PUSH Bytes
MIRP[min,black] cvt_8 48   ;Move Indirect Relative Point
                           #--- PUSHB_5   30 16 5 22 13 ;PUSH Bytes
CALL            13 22 5 16 30 ;CALL function
                           #--- PUSHB_2   30 8      ;PUSH Bytes
MIRP[min,black] cvt_8 30   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   54        ;PUSH Bytes
MDAP[rnd]       54         ;Move Direct Absolute Point
                           #--- PUSHB_1   8         ;PUSH Bytes
MDRP[rp0,rnd,white] 8          ;Move Direct Relative Point
                           #--- PUSHB_1   19        ;PUSH Bytes
SHP[rp2]        19         ;SHift Point using reference point
                           #--- PUSHB_5   51 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 51 ;CALL function
                           #--- PUSHB_1   39        ;PUSH Bytes
SHP[rp2]        39         ;SHift Point using reference point
                           #--- PUSHB_1   51        ;PUSH Bytes
SRP0            51         ;Set Reference Point 0
                           #--- PUSHB_2   45 1      ;PUSH Bytes
CALL            1 45       ;CALL function
                           #--- PUSHB_2   13 33     ;PUSH Bytes
SHP[rp2]        33         ;SHift Point using reference point
SHP[rp2]        13         ;SHift Point using reference point
                           #--- PUSHB_2   2 10      ;PUSH Bytes
MIRP[min,black] estemw 2   ;Move Indirect Relative Point
                           #--- PUSHB_1   25        ;PUSH Bytes
SHP[rp2]        25         ;SHift Point using reference point
                           #--- PUSHB_1   2         ;PUSH Bytes
SRP0            2          ;Set Reference Point 0
                           #--- PUSHB_2   27 1      ;PUSH Bytes
CALL            1 27       ;CALL function
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   55 1      ;PUSH Bytes
CALL            1 55       ;CALL function
                           #--- PUSHB_2   45 51     ;PUSH Bytes
SRP1            51         ;Set Reference Point 1
SRP2            45         ;Set Reference Point 2
                           #--- PUSHB_4   5 11 16 22 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              22 16 11 5 ;Interpolate Point
                           #--- PUSHB_2   27 2      ;PUSH Bytes
SRP1            2          ;Set Reference Point 1
SRP2            27         ;Set Reference Point 2
                           #--- PUSHB_1   1         ;PUSH Bytes
IP              1          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   48 42     ;PUSH Bytes
SRP1            42         ;Set Reference Point 1
SRP2            48         ;Set Reference Point 2
                           #--- PUSHB_3   8 2 27    ;PUSH Bytes
IP              27         ;Interpolate Point
IP              2          ;Interpolate Point
IP              8          ;Interpolate Point
                           #--- PUSHB_1   11        ;PUSH Bytes
SRP1            11         ;Set Reference Point 1
                           #--- PUSHB_1   26        ;PUSH Bytes
IP              26         ;Interpolate Point
                           #--- PUSHB_2   30 16     ;PUSH Bytes
SRP1            16         ;Set Reference Point 1
SRP2            30         ;Set Reference Point 2
                           #--- PUSHB_1   14        ;PUSH Bytes
IP              14         ;Interpolate Point
                           #--- PUSHB_1   36        ;PUSH Bytes
SRP1            36         ;Set Reference Point 1
                           #--- PUSHB_1   19        ;PUSH Bytes
IP              19         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E22': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_2   28 9      ;PUSH Bytes
MIRP[min,black] estemt 28  ;Move Indirect Relative Point
                           #--- PUSHB_3   30 4 0    ;PUSH Bytes
CALL            0 4 30     ;CALL function
                           #--- PUSHB_3   11 4 0    ;PUSH Bytes
CALL            0 4 11     ;CALL function
                           #--- PUSHB_2   38 8      ;PUSH Bytes
MIRP[min,black] cvt_8 38   ;Move Indirect Relative Point
                           #--- PUSHB_5   24 23 1 11 13 ;PUSH Bytes
CALL            13 11 1 23 24 ;CALL function
                           #--- PUSHB_2   24 9      ;PUSH Bytes
MIRP[min,black] estemt 24  ;Move Indirect Relative Point
                           #--- PUSHB_5   32 17 1 11 13 ;PUSH Bytes
CALL            13 11 1 17 32 ;CALL function
                           #--- PUSHB_2   32 8      ;PUSH Bytes
MIRP[min,black] cvt_8 32   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   44        ;PUSH Bytes
MDAP[rnd]       44         ;Move Direct Absolute Point
                           #--- PUSHB_1   2         ;PUSH Bytes
MDRP[rp0,rnd,white] 2          ;Move Direct Relative Point
                           #--- PUSHB_1   8         ;PUSH Bytes
SHP[rp2]        8          ;SHift Point using reference point
                           #--- PUSHB_2   28 10     ;PUSH Bytes
MIRP[min,black] estemw 28  ;Move Indirect Relative Point
                           #--- PUSHB_1   19        ;PUSH Bytes
SHP[rp2]        19         ;SHift Point using reference point
                           #--- PUSHB_1   28        ;PUSH Bytes
SRP0            28         ;Set Reference Point 0
                           #--- PUSHB_2   35 1      ;PUSH Bytes
CALL            1 35       ;CALL function
                           #--- PUSHB_5   14 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 14 ;CALL function
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP0            14         ;Set Reference Point 0
                           #--- PUSHB_2   29 1      ;PUSH Bytes
CALL            1 29       ;CALL function
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   45 1      ;PUSH Bytes
CALL            1 45       ;CALL function
                           #--- PUSHB_2   28 2      ;PUSH Bytes
SRP1            2          ;Set Reference Point 1
SRP2            28         ;Set Reference Point 2
                           #--- PUSHB_1   5         ;PUSH Bytes
IP              5          ;Interpolate Point
                           #--- PUSHB_1   35        ;PUSH Bytes
SRP1            35         ;Set Reference Point 1
                           #--- PUSHB_3   17 11 41  ;PUSH Bytes
IP              41         ;Interpolate Point
IP              11         ;Interpolate Point
IP              17         ;Interpolate Point
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP2            14         ;Set Reference Point 2
                           #--- PUSHB_2   23 24     ;PUSH Bytes
IP              24         ;Interpolate Point
IP              23         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   23 24     ;PUSH Bytes
SRP1            24         ;Set Reference Point 1
SRP2            23         ;Set Reference Point 2
                           #--- PUSHB_1   5         ;PUSH Bytes
IP              5          ;Interpolate Point
                           #--- PUSHB_2   32 17     ;PUSH Bytes
SRP1            17         ;Set Reference Point 1
SRP2            32         ;Set Reference Point 2
                           #--- PUSHB_2   8 19      ;PUSH Bytes
IP              19         ;Interpolate Point
IP              8          ;Interpolate Point
                           #--- PUSHB_1   38        ;PUSH Bytes
SRP1            38         ;Set Reference Point 1
                           #--- PUSHB_1   14        ;PUSH Bytes
IP              14         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E23': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_2   42 8      ;PUSH Bytes
MIRP[min,black] cvt_8 42   ;Move Indirect Relative Point
                           #--- PUSHB_3   23 4 0    ;PUSH Bytes
CALL            0 4 23     ;CALL function
                           #--- PUSHB_3   15 4 0    ;PUSH Bytes
CALL            0 4 15     ;CALL function
                           #--- PUSHB_2   32 6      ;PUSH Bytes
MIRP[min,black] estemtc 32 ;Move Indirect Relative Point
                           #--- PUSHB_3   20 3 0    ;PUSH Bytes
CALL            0 3 20     ;CALL function
                           #--- PUSHB_2   27 6      ;PUSH Bytes
MIRP[min,black] estemtc 27 ;Move Indirect Relative Point
                           #--- PUSHB_5   48 6 0 20 13 ;PUSH Bytes
CALL            13 20 0 6 48 ;CALL function
                           #--- PUSHB_2   48 8      ;PUSH Bytes
MIRP[min,black] cvt_8 48   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   54        ;PUSH Bytes
MDAP[rnd]       54         ;Move Direct Absolute Point
                           #--- PUSHB_1   3         ;PUSH Bytes
MDRP[rp0,rnd,white] 3          ;Move Direct Relative Point
                           #--- PUSHB_5   51 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 51 ;CALL function
                           #--- PUSHB_1   51        ;PUSH Bytes
SRP0            51         ;Set Reference Point 0
                           #--- PUSHB_2   8 1       ;PUSH Bytes
CALL            1 8        ;CALL function
                           #--- PUSHB_1   45        ;PUSH Bytes
SHP[rp2]        45         ;SHift Point using reference point
                           #--- PUSHB_2   39 10     ;PUSH Bytes
MIRP[min,black] estemw 39  ;Move Indirect Relative Point
                           #--- PUSHB_2   55 1      ;PUSH Bytes
CALL            1 55       ;CALL function
                           #--- PUSHB_2   8 51      ;PUSH Bytes
SRP1            51         ;Set Reference Point 1
SRP2            8          ;Set Reference Point 2
                           #--- PUSHB_6   0 6 15 32 42 48 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              48 42 32 15 6 0 ;Interpolate Point
                           #--- PUSHB_1   39        ;PUSH Bytes
SRP1            39         ;Set Reference Point 1
                           #--- PUSHB_4   17 18 27 30 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              30 27 18 17 ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   48 42     ;PUSH Bytes
SRP1            42         ;Set Reference Point 1
SRP2            48         ;Set Reference Point 2
                           #--- PUSHB_1   3         ;PUSH Bytes
IP              3          ;Interpolate Point
                           #--- PUSHB_1   6         ;PUSH Bytes
SRP1            6          ;Set Reference Point 1
                           #--- PUSHB_1   8         ;PUSH Bytes
IP              8          ;Interpolate Point
                           #--- PUSHB_1   27        ;PUSH Bytes
SRP2            27         ;Set Reference Point 2
                           #--- PUSHB_1   12        ;PUSH Bytes
IP              12         ;Interpolate Point
                           #--- PUSHB_1   32        ;PUSH Bytes
SRP1            32         ;Set Reference Point 1
                           #--- PUSHB_2   24 35     ;PUSH Bytes
IP              35         ;Interpolate Point
IP              24         ;Interpolate Point
                           #--- PUSHB_2   23 20     ;PUSH Bytes
SRP1            20         ;Set Reference Point 1
SRP2            23         ;Set Reference Point 2
                           #--- PUSHB_1   17        ;PUSH Bytes
IP              17         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E24': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   21 1 0    ;PUSH Bytes
CALL            0 1 21     ;CALL function
                           #--- PUSHB_2   35 8      ;PUSH Bytes
MIRP[min,black] cvt_8 35   ;Move Indirect Relative Point
                           #--- PUSHB_3   31 4 0    ;PUSH Bytes
CALL            0 4 31     ;CALL function
                           #--- PUSHB_2   5 6       ;PUSH Bytes
MIRP[min,black] estemtc 5  ;Move Indirect Relative Point
                           #--- PUSHB_5   41 15 21 31 13 ;PUSH Bytes
CALL            13 31 21 15 41 ;CALL function
                           #--- PUSHB_2   41 8      ;PUSH Bytes
MIRP[min,black] cvt_8 41   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   47        ;PUSH Bytes
MDAP[rnd]       47         ;Move Direct Absolute Point
                           #--- PUSHB_1   25        ;PUSH Bytes
MDRP[rp0,rnd,white] 25         ;Move Direct Relative Point
                           #--- PUSHB_2   13 10     ;PUSH Bytes
MIRP[min,black] estemw 13  ;Move Indirect Relative Point
                           #--- PUSHB_1   44        ;PUSH Bytes
SHP[rp2]        44         ;SHift Point using reference point
                           #--- PUSHB_1   13        ;PUSH Bytes
SRP0            13         ;Set Reference Point 0
                           #--- PUSHB_2   38 1      ;PUSH Bytes
CALL            1 38       ;CALL function
                           #--- PUSHB_5   18 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 18 ;CALL function
                           #--- PUSHB_1   18        ;PUSH Bytes
SRP0            18         ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   48 1      ;PUSH Bytes
CALL            1 48       ;CALL function
                           #--- PUSHB_2   13 25     ;PUSH Bytes
SRP1            25         ;Set Reference Point 1
SRP2            13         ;Set Reference Point 2
                           #--- PUSHB_2   8 27      ;PUSH Bytes
IP              27         ;Interpolate Point
IP              8          ;Interpolate Point
                           #--- PUSHB_1   38        ;PUSH Bytes
SRP1            38         ;Set Reference Point 1
                           #--- PUSHB_5   9 15 21 35 41 ;PUSH Bytes
                           #--- DEPTH     #5        ;DEPTH of the stack
SLOOP           5          ;Set LOOP variable
IP              41 35 21 15 9 ;Interpolate Point
                           #--- PUSHB_1   18        ;PUSH Bytes
SRP2            18         ;Set Reference Point 2
                           #--- PUSHB_2   5 31      ;PUSH Bytes
IP              31         ;Interpolate Point
IP              5          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   41 35     ;PUSH Bytes
SRP1            35         ;Set Reference Point 1
SRP2            41         ;Set Reference Point 2
                           #--- PUSHB_1   18        ;PUSH Bytes
IP              18         ;Interpolate Point
                           #--- PUSHB_1   15        ;PUSH Bytes
SRP1            15         ;Set Reference Point 1
                           #--- PUSHB_1   13        ;PUSH Bytes
IP              13         ;Interpolate Point
                           #--- PUSHB_1   5         ;PUSH Bytes
SRP2            5          ;Set Reference Point 2
                           #--- PUSHB_3   10 27 28  ;PUSH Bytes
IP              28         ;Interpolate Point
IP              27         ;Interpolate Point
IP              10         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E25': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_3   17 1 0    ;PUSH Bytes
CALL            0 1 17     ;CALL function
                           #--- PUSHB_2   42 8      ;PUSH Bytes
MIRP[min,black] cvt_8 42   ;Move Indirect Relative Point
                           #--- PUSHB_3   38 4 0    ;PUSH Bytes
CALL            0 4 38     ;CALL function
                           #--- PUSHB_2   31 6      ;PUSH Bytes
MIRP[min,black] estemtc 31 ;Move Indirect Relative Point
                           #--- PUSHB_5   48 11 17 38 13 ;PUSH Bytes
CALL            13 38 17 11 48 ;CALL function
                           #--- PUSHB_2   48 8      ;PUSH Bytes
MIRP[min,black] cvt_8 48   ;Move Indirect Relative Point
                           #--- PUSHB_5   24 5 17 38 13 ;PUSH Bytes
CALL            13 38 17 5 24 ;CALL function
                           #--- PUSHB_2   24 6      ;PUSH Bytes
MIRP[min,black] estemtc 24 ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   54        ;PUSH Bytes
MDAP[rnd]       54         ;Move Direct Absolute Point
                           #--- PUSHB_1   21        ;PUSH Bytes
MDRP[rp0,rnd,white] 21         ;Move Direct Relative Point
                           #--- PUSHB_2   9 10      ;PUSH Bytes
MIRP[min,black] estemw 9   ;Move Indirect Relative Point
                           #--- PUSHB_1   51        ;PUSH Bytes
SHP[rp2]        51         ;SHift Point using reference point
                           #--- PUSHB_1   9         ;PUSH Bytes
SRP0            9          ;Set Reference Point 0
                           #--- PUSHB_2   45 1      ;PUSH Bytes
CALL            1 45       ;CALL function
                           #--- PUSHB_5   14 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 14 ;CALL function
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP0            14         ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_1   27        ;PUSH Bytes
SHP[rp2]        27         ;SHift Point using reference point
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   55 1      ;PUSH Bytes
CALL            1 55       ;CALL function
                           #--- PUSHB_2   9 21      ;PUSH Bytes
SRP1            21         ;Set Reference Point 1
SRP2            9          ;Set Reference Point 2
                           #--- PUSHB_1   34        ;PUSH Bytes
IP              34         ;Interpolate Point
                           #--- PUSHB_1   45        ;PUSH Bytes
SRP1            45         ;Set Reference Point 1
                           #--- PUSHB_4   11 17 42 48 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              48 42 17 11 ;Interpolate Point
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP2            14         ;Set Reference Point 2
                           #--- PUSHB_4   5 24 31 38 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              38 31 24 5 ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   48 42     ;PUSH Bytes
SRP1            42         ;Set Reference Point 1
SRP2            48         ;Set Reference Point 2
                           #--- PUSHB_1   14        ;PUSH Bytes
IP              14         ;Interpolate Point
                           #--- PUSHB_1   11        ;PUSH Bytes
SRP1            11         ;Set Reference Point 1
                           #--- PUSHB_1   9         ;PUSH Bytes
IP              9          ;Interpolate Point
                           #--- PUSHB_1   5         ;PUSH Bytes
SRP2            5          ;Set Reference Point 2
                           #--- PUSHB_1   27        ;PUSH Bytes
IP              27         ;Interpolate Point
                           #--- PUSHB_2   31 24     ;PUSH Bytes
SRP1            24         ;Set Reference Point 1
SRP2            31         ;Set Reference Point 2
                           #--- PUSHB_2   34 35     ;PUSH Bytes
IP              35         ;Interpolate Point
IP              34         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E26': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   16 1 0    ;PUSH Bytes
CALL            0 1 16     ;CALL function
                           #--- PUSHB_2   35 8      ;PUSH Bytes
MIRP[min,black] cvt_8 35   ;Move Indirect Relative Point
                           #--- PUSHB_3   31 4 0    ;PUSH Bytes
CALL            0 4 31     ;CALL function
                           #--- PUSHB_2   5 6       ;PUSH Bytes
MIRP[min,black] estemtc 5  ;Move Indirect Relative Point
                           #--- PUSHB_5   41 22 16 31 13 ;PUSH Bytes
CALL            13 31 16 22 41 ;CALL function
                           #--- PUSHB_2   41 8      ;PUSH Bytes
MIRP[min,black] cvt_8 41   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   47        ;PUSH Bytes
MDAP[rnd]       47         ;Move Direct Absolute Point
                           #--- PUSHB_1   19        ;PUSH Bytes
MDRP[rp0,rnd,white] 19         ;Move Direct Relative Point
                           #--- PUSHB_5   44 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 44 ;CALL function
                           #--- PUSHB_1   44        ;PUSH Bytes
SRP0            44         ;Set Reference Point 0
                           #--- PUSHB_2   38 1      ;PUSH Bytes
CALL            1 38       ;CALL function
                           #--- PUSHB_1   24        ;PUSH Bytes
SHP[rp2]        24         ;SHift Point using reference point
                           #--- PUSHB_2   13 10     ;PUSH Bytes
MIRP[min,black] estemw 13  ;Move Indirect Relative Point
                           #--- PUSHB_1   13        ;PUSH Bytes
SRP0            13         ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   48 1      ;PUSH Bytes
CALL            1 48       ;CALL function
                           #--- PUSHB_2   44 19     ;PUSH Bytes
SRP1            19         ;Set Reference Point 1
SRP2            44         ;Set Reference Point 2
                           #--- PUSHB_1   28        ;PUSH Bytes
IP              28         ;Interpolate Point
                           #--- PUSHB_1   38        ;PUSH Bytes
SRP1            38         ;Set Reference Point 1
                           #--- PUSHB_2   16 22     ;PUSH Bytes
IP              22         ;Interpolate Point
IP              16         ;Interpolate Point
                           #--- PUSHB_1   13        ;PUSH Bytes
SRP2            13         ;Set Reference Point 2
                           #--- PUSHB_2   8 27      ;PUSH Bytes
IP              27         ;Interpolate Point
IP              8          ;Interpolate Point
                           #--- PUSHB_1   1         ;PUSH Bytes
SRP1            1          ;Set Reference Point 1
                           #--- PUSHB_3   5 9 31    ;PUSH Bytes
IP              31         ;Interpolate Point
IP              9          ;Interpolate Point
IP              5          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   41 35     ;PUSH Bytes
SRP1            35         ;Set Reference Point 1
SRP2            41         ;Set Reference Point 2
                           #--- PUSHB_2   13 19     ;PUSH Bytes
IP              19         ;Interpolate Point
IP              13         ;Interpolate Point
                           #--- PUSHB_1   22        ;PUSH Bytes
SRP1            22         ;Set Reference Point 1
                           #--- PUSHB_1   24        ;PUSH Bytes
IP              24         ;Interpolate Point
                           #--- PUSHB_1   5         ;PUSH Bytes
SRP2            5          ;Set Reference Point 2
                           #--- PUSHB_3   12 27 28  ;PUSH Bytes
IP              28         ;Interpolate Point
IP              27         ;Interpolate Point
IP              12         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E27': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_2   26 7      ;PUSH Bytes
MIRP[min,black] cvt_7 26   ;Move Indirect Relative Point
                           #--- PUSHB_3   19 4 0    ;PUSH Bytes
CALL            0 4 19     ;CALL function
                           #--- PUSHB_2   12 6      ;PUSH Bytes
MIRP[min,black] estemtc 12 ;Move Indirect Relative Point
                           #--- PUSHB_5   32 6 0 19 13 ;PUSH Bytes
CALL            13 19 0 6 32 ;CALL function
                           #--- PUSHB_2   32 7      ;PUSH Bytes
MIRP[min,black] cvt_7 32   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   38        ;PUSH Bytes
MDAP[rnd]       38         ;Move Direct Absolute Point
                           #--- PUSHB_1   3         ;PUSH Bytes
MDRP[rp0,rnd,white] 3          ;Move Direct Relative Point
                           #--- PUSHB_5   35 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 35 ;CALL function
                           #--- PUSHB_1   35        ;PUSH Bytes
SRP0            35         ;Set Reference Point 0
                           #--- PUSHB_2   8 1       ;PUSH Bytes
CALL            1 8        ;CALL function
                           #--- PUSHB_2   23 10     ;PUSH Bytes
MIRP[min,black] estemw 23  ;Move Indirect Relative Point
                           #--- PUSHB_1   23        ;PUSH Bytes
SRP0            23         ;Set Reference Point 0
                           #--- PUSHB_2   29 10     ;PUSH Bytes
MIRP[min,black] estemw 29  ;Move Indirect Relative Point
                           #--- PUSHB_1   29        ;PUSH Bytes
MDAP[rnd]       29         ;Move Direct Absolute Point
                           #--- PUSHB_2   39 1      ;PUSH Bytes
CALL            1 39       ;CALL function
                           #--- PUSHB_2   35 3      ;PUSH Bytes
SRP1            3          ;Set Reference Point 1
SRP2            35         ;Set Reference Point 2
                           #--- PUSHB_2   12 19     ;PUSH Bytes
IP              19         ;Interpolate Point
IP              12         ;Interpolate Point
                           #--- PUSHB_1   8         ;PUSH Bytes
SRP1            8          ;Set Reference Point 1
                           #--- PUSHB_4   0 6 26 32 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              32 26 6 0  ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   32 26     ;PUSH Bytes
SRP1            26         ;Set Reference Point 1
SRP2            32         ;Set Reference Point 2
                           #--- PUSHB_1   3         ;PUSH Bytes
IP              3          ;Interpolate Point
                           #--- PUSHB_1   6         ;PUSH Bytes
SRP1            6          ;Set Reference Point 1
                           #--- PUSHB_1   8         ;PUSH Bytes
IP              8          ;Interpolate Point
                           #--- PUSHB_1   12        ;PUSH Bytes
SRP2            12         ;Set Reference Point 2
                           #--- PUSHB_2   15 16     ;PUSH Bytes
IP              16         ;Interpolate Point
IP              15         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E28': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   35 1 0    ;PUSH Bytes
CALL            0 1 35     ;CALL function
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_3   44 4 0    ;PUSH Bytes
CALL            0 4 44     ;CALL function
                           #--- PUSHB_2   11 6      ;PUSH Bytes
MIRP[min,black] estemtc 11 ;Move Indirect Relative Point
                           #--- PUSHB_5   29 54 35 44 13 ;PUSH Bytes
CALL            13 44 35 54 29 ;CALL function
                           #--- PUSHB_2   29 8      ;PUSH Bytes
MIRP[min,black] cvt_8 29   ;Move Indirect Relative Point
                           #--- PUSHB_5   23 60 35 44 13 ;PUSH Bytes
CALL            13 44 35 60 23 ;CALL function
                           #--- PUSHB_2   23 8      ;PUSH Bytes
MIRP[min,black] cvt_8 23   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   66        ;PUSH Bytes
MDAP[rnd]       66         ;Move Direct Absolute Point
                           #--- PUSHB_1   41        ;PUSH Bytes
MDRP[rp0,rnd,white] 41         ;Move Direct Relative Point
                           #--- PUSHB_2   14 10     ;PUSH Bytes
MIRP[min,black] estemw 14  ;Move Indirect Relative Point
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP0            14         ;Set Reference Point 0
                           #--- PUSHB_2   57 1      ;PUSH Bytes
CALL            1 57       ;CALL function
                           #--- PUSHB_5   26 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 26 ;CALL function
                           #--- PUSHB_1   26        ;PUSH Bytes
SRP0            26         ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   67 1      ;PUSH Bytes
CALL            1 67       ;CALL function
                           #--- PUSHB_2   14 41     ;PUSH Bytes
SRP1            41         ;Set Reference Point 1
SRP2            14         ;Set Reference Point 2
                           #--- PUSHB_1   35        ;PUSH Bytes
IP              35         ;Interpolate Point
                           #--- PUSHB_1   57        ;PUSH Bytes
SRP1            57         ;Set Reference Point 1
                           #--- PUSHB_6   11 23 29 34 44 63 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              63 44 34 29 23 11 ;Interpolate Point
                           #--- PUSHB_1   26        ;PUSH Bytes
SRP2            26         ;Set Reference Point 2
                           #--- PUSHB_3   6 7 9     ;PUSH Bytes
IP              9          ;Interpolate Point
IP              7          ;Interpolate Point
IP              6          ;Interpolate Point
                           #--- PUSHB_1   1         ;PUSH Bytes
SRP1            1          ;Set Reference Point 1
                           #--- PUSHB_2   4 46      ;PUSH Bytes
IP              46         ;Interpolate Point
IP              4          ;Interpolate Point
                           #--- PUSHB_1   0         ;PUSH Bytes
SRP2            0          ;Set Reference Point 2
                           #--- PUSHB_2   48 51     ;PUSH Bytes
IP              51         ;Interpolate Point
IP              48         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   29 35     ;PUSH Bytes
SRP1            35         ;Set Reference Point 1
SRP2            29         ;Set Reference Point 2
                           #--- PUSHB_2   17 39     ;PUSH Bytes
IP              39         ;Interpolate Point
IP              17         ;Interpolate Point
                           #--- PUSHB_1   54        ;PUSH Bytes
SRP1            54         ;Set Reference Point 1
                           #--- PUSHB_1   32        ;PUSH Bytes
IP              32         ;Interpolate Point
                           #--- PUSHB_1   60        ;PUSH Bytes
SRP2            60         ;Set Reference Point 2
                           #--- PUSHB_3   14 41 26  ;PUSH Bytes
IP              26         ;Interpolate Point
IP              41         ;Interpolate Point
IP              14         ;Interpolate Point
                           #--- PUSHB_1   23        ;PUSH Bytes
SRP1            23         ;Set Reference Point 1
                           #--- PUSHB_1   6         ;PUSH Bytes
IP              6          ;Interpolate Point
                           #--- PUSHB_1   11        ;PUSH Bytes
SRP2            11         ;Set Reference Point 2
                           #--- PUSHB_2   7 4       ;PUSH Bytes
IP              4          ;Interpolate Point
IP              7          ;Interpolate Point
                           #--- PUSHB_1   44        ;PUSH Bytes
SRP1            44         ;Set Reference Point 1
                           #--- PUSHB_2   46 51     ;PUSH Bytes
IP              51         ;Interpolate Point
IP              46         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E29': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_2   14 9      ;PUSH Bytes
MIRP[min,black] estemt 14  ;Move Indirect Relative Point
                           #--- PUSHB_3   33 4 0    ;PUSH Bytes
CALL            0 4 33     ;CALL function
                           #--- PUSHB_3   10 4 0    ;PUSH Bytes
CALL            0 4 10     ;CALL function
                           #--- PUSHB_2   47 8      ;PUSH Bytes
MIRP[min,black] cvt_8 47   ;Move Indirect Relative Point
                           #--- PUSHB_5   18 30 1 10 13 ;PUSH Bytes
CALL            13 10 1 30 18 ;CALL function
                           #--- PUSHB_2   18 8      ;PUSH Bytes
MIRP[min,black] cvt_8 18   ;Move Indirect Relative Point
                           #--- PUSHB_5   41 4 1 10 13 ;PUSH Bytes
CALL            13 10 1 4 41 ;CALL function
                           #--- PUSHB_2   41 8      ;PUSH Bytes
MIRP[min,black] cvt_8 41   ;Move Indirect Relative Point
                           #--- PUSHB_1   59        ;PUSH Bytes
DUP             59         ;DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
SRP1            &_DUP_2    ;Set Reference Point 1
                           #--- PUSHB_5   24 7 0 40 4 ;PUSH Bytes
CALL            4 40 0 7 24 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   65        ;PUSH Bytes
MDAP[rnd]       65         ;Move Direct Absolute Point
                           #--- PUSHB_1   7         ;PUSH Bytes
MDRP[rp0,rnd,white] 7          ;Move Direct Relative Point
                           #--- PUSHB_5   50 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 50 ;CALL function
                           #--- PUSHB_1   50        ;PUSH Bytes
SRP0            50         ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_1   44        ;PUSH Bytes
SHP[rp2]        44         ;SHift Point using reference point
                           #--- PUSHB_2   14 10     ;PUSH Bytes
MIRP[min,black] estemw 14  ;Move Indirect Relative Point
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP0            14         ;Set Reference Point 0
                           #--- PUSHB_2   21 1      ;PUSH Bytes
CALL            1 21       ;CALL function
                           #--- PUSHB_5   62 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 62 ;CALL function
                           #--- PUSHB_1   62        ;PUSH Bytes
SRP0            62         ;Set Reference Point 0
                           #--- PUSHB_2   56 1      ;PUSH Bytes
CALL            1 56       ;CALL function
                           #--- PUSHB_5   27 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 27 ;CALL function
                           #--- PUSHB_1   27        ;PUSH Bytes
SRP0            27         ;Set Reference Point 0
                           #--- PUSHB_2   15 1      ;PUSH Bytes
CALL            1 15       ;CALL function
                           #--- PUSHB_1   32        ;PUSH Bytes
SHP[rp2]        32         ;SHift Point using reference point
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_1   34        ;PUSH Bytes
SHP[rp2]        34         ;SHift Point using reference point
                           #--- PUSHB_2   66 1      ;PUSH Bytes
CALL            1 66       ;CALL function
                           #--- PUSHB_2   1 50      ;PUSH Bytes
SRP1            50         ;Set Reference Point 1
SRP2            1          ;Set Reference Point 2
                           #--- PUSHB_4   4 10 41 47 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              47 41 10 4 ;Interpolate Point
                           #--- PUSHB_2   56 62     ;PUSH Bytes
SRP1            62         ;Set Reference Point 1
SRP2            56         ;Set Reference Point 2
                           #--- PUSHB_1   24        ;PUSH Bytes
IP              24         ;Interpolate Point
                           #--- PUSHB_1   27        ;PUSH Bytes
SRP1            27         ;Set Reference Point 1
                           #--- PUSHB_2   18 30     ;PUSH Bytes
IP              30         ;Interpolate Point
IP              18         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   30 18     ;PUSH Bytes
SRP1            18         ;Set Reference Point 1
SRP2            30         ;Set Reference Point 2
                           #--- PUSHB_2   16 40     ;PUSH Bytes
IP              40         ;Interpolate Point
IP              16         ;Interpolate Point
                           #--- PUSHB_1   59        ;PUSH Bytes
SRP1            59         ;Set Reference Point 1
                           #--- PUSHB_5   27 21 32 38 53 ;PUSH Bytes
                           #--- DEPTH     #5        ;DEPTH of the stack
SLOOP           5          ;Set LOOP variable
IP              53 38 32 21 27 ;Interpolate Point
                           #--- PUSHB_2   24 4      ;PUSH Bytes
SRP1            4          ;Set Reference Point 1
SRP2            24         ;Set Reference Point 2
                           #--- PUSHB_2   2 35      ;PUSH Bytes
IP              35         ;Interpolate Point
IP              2          ;Interpolate Point
                           #--- PUSHB_1   41        ;PUSH Bytes
SRP1            41         ;Set Reference Point 1
                           #--- PUSHB_1   37        ;PUSH Bytes
IP              37         ;Interpolate Point
                           #--- PUSHB_1   47        ;PUSH Bytes
SRP2            47         ;Set Reference Point 2
                           #--- PUSHB_1   7         ;PUSH Bytes
IP              7          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E2A': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_3   17 1 0    ;PUSH Bytes
CALL            0 1 17     ;CALL function
                           #--- PUSHB_2   54 8      ;PUSH Bytes
MIRP[min,black] cvt_8 54   ;Move Indirect Relative Point
                           #--- PUSHB_3   44 4 0    ;PUSH Bytes
CALL            0 4 44     ;CALL function
                           #--- PUSHB_2   37 6      ;PUSH Bytes
MIRP[min,black] estemtc 37 ;Move Indirect Relative Point
                           #--- PUSHB_5   60 11 17 44 13 ;PUSH Bytes
CALL            13 44 17 11 60 ;CALL function
                           #--- PUSHB_2   60 8      ;PUSH Bytes
MIRP[min,black] cvt_8 60   ;Move Indirect Relative Point
                           #--- PUSHB_5   24 5 17 44 13 ;PUSH Bytes
CALL            13 44 17 5 24 ;CALL function
                           #--- PUSHB_2   24 6      ;PUSH Bytes
MIRP[min,black] estemtc 24 ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   66        ;PUSH Bytes
MDAP[rnd]       66         ;Move Direct Absolute Point
                           #--- PUSHB_1   21        ;PUSH Bytes
MDRP[rp0,rnd,white] 21         ;Move Direct Relative Point
                           #--- PUSHB_2   9 10      ;PUSH Bytes
MIRP[min,black] estemw 9   ;Move Indirect Relative Point
                           #--- PUSHB_1   63        ;PUSH Bytes
SHP[rp2]        63         ;SHift Point using reference point
                           #--- PUSHB_1   9         ;PUSH Bytes
SRP0            9          ;Set Reference Point 0
                           #--- PUSHB_2   57 1      ;PUSH Bytes
CALL            1 57       ;CALL function
                           #--- PUSHB_5   14 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 14 ;CALL function
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP0            14         ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_1   27        ;PUSH Bytes
SHP[rp2]        27         ;SHift Point using reference point
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   67 1      ;PUSH Bytes
CALL            1 67       ;CALL function
                           #--- PUSHB_2   9 21      ;PUSH Bytes
SRP1            21         ;Set Reference Point 1
SRP2            9          ;Set Reference Point 2
                           #--- PUSHB_1   40        ;PUSH Bytes
IP              40         ;Interpolate Point
                           #--- PUSHB_1   57        ;PUSH Bytes
SRP1            57         ;Set Reference Point 1
                           #--- PUSHB_4   11 17 54 60 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              60 54 17 11 ;Interpolate Point
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP2            14         ;Set Reference Point 2
                           #--- PUSHB_3   5 24 37   ;PUSH Bytes
IP              37         ;Interpolate Point
IP              24         ;Interpolate Point
IP              5          ;Interpolate Point
                           #--- PUSHB_1   1         ;PUSH Bytes
SRP1            1          ;Set Reference Point 1
                           #--- PUSHB_3   33 35 46  ;PUSH Bytes
IP              46         ;Interpolate Point
IP              35         ;Interpolate Point
IP              33         ;Interpolate Point
                           #--- PUSHB_1   0         ;PUSH Bytes
SRP2            0          ;Set Reference Point 2
                           #--- PUSHB_2   48 51     ;PUSH Bytes
IP              51         ;Interpolate Point
IP              48         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   60 54     ;PUSH Bytes
SRP1            54         ;Set Reference Point 1
SRP2            60         ;Set Reference Point 2
                           #--- PUSHB_1   14        ;PUSH Bytes
IP              14         ;Interpolate Point
                           #--- PUSHB_1   11        ;PUSH Bytes
SRP1            11         ;Set Reference Point 1
                           #--- PUSHB_1   9         ;PUSH Bytes
IP              9          ;Interpolate Point
                           #--- PUSHB_1   5         ;PUSH Bytes
SRP2            5          ;Set Reference Point 2
                           #--- PUSHB_1   27        ;PUSH Bytes
IP              27         ;Interpolate Point
                           #--- PUSHB_1   24        ;PUSH Bytes
SRP1            24         ;Set Reference Point 1
                           #--- PUSHB_1   32        ;PUSH Bytes
IP              32         ;Interpolate Point
                           #--- PUSHB_1   37        ;PUSH Bytes
SRP2            37         ;Set Reference Point 2
                           #--- PUSHB_4   30 33 40 41 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              41 40 33 30 ;Interpolate Point
                           #--- PUSHB_1   44        ;PUSH Bytes
SRP1            44         ;Set Reference Point 1
                           #--- PUSHB_2   46 51     ;PUSH Bytes
IP              51         ;Interpolate Point
IP              46         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E2B': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   8 1 0     ;PUSH Bytes
CALL            0 1 8      ;CALL function
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_3   17 4 0    ;PUSH Bytes
CALL            0 4 17     ;CALL function
                           #--- PUSHB_1   28        ;PUSH Bytes
SHP[rp1]        28         ;SHift Point using reference point
                           #--- PUSHB_2   42 8      ;PUSH Bytes
MIRP[min,black] cvt_8 42   ;Move Indirect Relative Point
                           #--- PUSHB_1   54        ;PUSH Bytes
SHP[rp2]        54         ;SHift Point using reference point
                           #--- PUSHB_5   36 11 8 17 13 ;PUSH Bytes
CALL            13 17 8 11 36 ;CALL function
                           #--- PUSHB_2   36 8      ;PUSH Bytes
MIRP[min,black] cvt_8 36   ;Move Indirect Relative Point
                           #--- PUSHB_1   48        ;PUSH Bytes
SHP[rp2]        48         ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   60        ;PUSH Bytes
MDAP[rnd]       60         ;Move Direct Absolute Point
                           #--- PUSHB_1   14        ;PUSH Bytes
MDRP[rp0,rnd,white] 14         ;Move Direct Relative Point
                           #--- PUSHB_5   45 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 45 ;CALL function
                           #--- PUSHB_1   45        ;PUSH Bytes
SRP0            45         ;Set Reference Point 0
                           #--- PUSHB_2   39 1      ;PUSH Bytes
CALL            1 39       ;CALL function
                           #--- PUSHB_1   8         ;PUSH Bytes
SHP[rp2]        8          ;SHift Point using reference point
                           #--- PUSHB_2   20 10     ;PUSH Bytes
MIRP[min,black] estemw 20  ;Move Indirect Relative Point
                           #--- PUSHB_1   7         ;PUSH Bytes
SHP[rp2]        7          ;SHift Point using reference point
                           #--- PUSHB_1   20        ;PUSH Bytes
SRP0            20         ;Set Reference Point 0
                           #--- PUSHB_2   26 1      ;PUSH Bytes
CALL            1 26       ;CALL function
                           #--- PUSHB_5   57 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 57 ;CALL function
                           #--- PUSHB_1   57        ;PUSH Bytes
SRP0            57         ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_1   31        ;PUSH Bytes
SHP[rp2]        31         ;SHift Point using reference point
                           #--- PUSHB_1   0         ;PUSH Bytes
SRP0            0          ;Set Reference Point 0
                           #--- PUSHB_5   51 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 51 ;CALL function
                           #--- PUSHB_1   51        ;PUSH Bytes
MDAP[rnd]       51         ;Move Direct Absolute Point
                           #--- PUSHB_2   61 1      ;PUSH Bytes
CALL            1 61       ;CALL function
                           #--- PUSHB_2   39 45     ;PUSH Bytes
SRP1            45         ;Set Reference Point 1
SRP2            39         ;Set Reference Point 2
                           #--- PUSHB_2   11 17     ;PUSH Bytes
IP              17         ;Interpolate Point
IP              11         ;Interpolate Point
                           #--- PUSHB_2   57 26     ;PUSH Bytes
SRP1            26         ;Set Reference Point 1
SRP2            57         ;Set Reference Point 2
                           #--- PUSHB_1   24        ;PUSH Bytes
IP              24         ;Interpolate Point
                           #--- PUSHB_2   51 1      ;PUSH Bytes
SRP1            1          ;Set Reference Point 1
SRP2            51         ;Set Reference Point 2
                           #--- PUSHB_2   48 54     ;PUSH Bytes
IP              54         ;Interpolate Point
IP              48         ;Interpolate Point
                           #--- PUSHB_1   0         ;PUSH Bytes
SRP1            0          ;Set Reference Point 1
                           #--- PUSHB_2   29 33     ;PUSH Bytes
IP              33         ;Interpolate Point
IP              29         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   11 8      ;PUSH Bytes
SRP1            8          ;Set Reference Point 1
SRP2            11         ;Set Reference Point 2
                           #--- PUSHB_2   4 21      ;PUSH Bytes
IP              21         ;Interpolate Point
IP              4          ;Interpolate Point
                           #--- PUSHB_1   36        ;PUSH Bytes
SRP1            36         ;Set Reference Point 1
                           #--- PUSHB_3   9 24 33   ;PUSH Bytes
IP              33         ;Interpolate Point
IP              24         ;Interpolate Point
IP              9          ;Interpolate Point
                           #--- PUSHB_1   42        ;PUSH Bytes
SRP2            42         ;Set Reference Point 2
                           #--- PUSHB_3   26 31 14  ;PUSH Bytes
IP              14         ;Interpolate Point
IP              31         ;Interpolate Point
IP              26         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E2C': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   4 1 0     ;PUSH Bytes
CALL            0 1 4      ;CALL function
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_3   35 5 0    ;PUSH Bytes
CALL            0 5 35     ;CALL function
                           #--- PUSHB_3   29 5 0    ;PUSH Bytes
CALL            0 5 29     ;CALL function
                           #--- PUSHB_2   58 8      ;PUSH Bytes
MIRP[min,black] cvt_8 58   ;Move Indirect Relative Point
                           #--- PUSHB_3   13 4 0    ;PUSH Bytes
CALL            0 4 13     ;CALL function
                           #--- PUSHB_2   46 8      ;PUSH Bytes
MIRP[min,black] cvt_8 46   ;Move Indirect Relative Point
                           #--- PUSHB_1   52        ;PUSH Bytes
DUP             52         ;DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
SRP1            &_DUP_2    ;Set Reference Point 1
                           #--- PUSHB_2   23 8      ;PUSH Bytes
MIRP[min,black] cvt_8 23   ;Move Indirect Relative Point
                           #--- PUSHB_5   40 7 4 13 13 ;PUSH Bytes
CALL            13 13 4 7 40 ;CALL function
                           #--- PUSHB_2   40 8      ;PUSH Bytes
MIRP[min,black] cvt_8 40   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   64        ;PUSH Bytes
MDAP[rnd]       64         ;Move Direct Absolute Point
                           #--- PUSHB_1   10        ;PUSH Bytes
MDRP[rp0,rnd,white] 10         ;Move Direct Relative Point
                           #--- PUSHB_5   49 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 49 ;CALL function
                           #--- PUSHB_1   49        ;PUSH Bytes
SRP0            49         ;Set Reference Point 0
                           #--- PUSHB_2   4 1       ;PUSH Bytes
CALL            1 4        ;CALL function
                           #--- PUSHB_1   43        ;PUSH Bytes
SHP[rp2]        43         ;SHift Point using reference point
                           #--- PUSHB_2   17 10     ;PUSH Bytes
MIRP[min,black] estemw 17  ;Move Indirect Relative Point
                           #--- PUSHB_1   3         ;PUSH Bytes
SHP[rp2]        3          ;SHift Point using reference point
                           #--- PUSHB_1   17        ;PUSH Bytes
SRP0            17         ;Set Reference Point 0
                           #--- PUSHB_2   26 1      ;PUSH Bytes
CALL            1 26       ;CALL function
                           #--- PUSHB_5   61 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 61 ;CALL function
                           #--- PUSHB_1   61        ;PUSH Bytes
SRP0            61         ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_1   20        ;PUSH Bytes
SHP[rp2]        20         ;SHift Point using reference point
                           #--- PUSHB_2   0 12      ;PUSH Bytes
MIRP[min,black] ecstemw 0  ;Move Indirect Relative Point
                           #--- PUSHB_2   65 1      ;PUSH Bytes
CALL            1 65       ;CALL function
                           #--- PUSHB_2   4 49      ;PUSH Bytes
SRP1            49         ;Set Reference Point 1
SRP2            4          ;Set Reference Point 2
                           #--- PUSHB_4   7 13 40 46 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              46 40 13 7 ;Interpolate Point
                           #--- PUSHB_2   26 17     ;PUSH Bytes
SRP1            17         ;Set Reference Point 1
SRP2            26         ;Set Reference Point 2
                           #--- PUSHB_1   18        ;PUSH Bytes
IP              18         ;Interpolate Point
                           #--- PUSHB_1   61        ;PUSH Bytes
SRP1            61         ;Set Reference Point 1
                           #--- PUSHB_2   2 19      ;PUSH Bytes
IP              19         ;Interpolate Point
IP              2          ;Interpolate Point
                           #--- PUSHB_1   1         ;PUSH Bytes
SRP2            1          ;Set Reference Point 2
                           #--- PUSHB_4   23 29 52 58 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              58 52 29 23 ;Interpolate Point
                           #--- PUSHB_1   0         ;PUSH Bytes
SRP1            0          ;Set Reference Point 1
                           #--- PUSHB_2   32 55     ;PUSH Bytes
IP              55         ;Interpolate Point
IP              32         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   7 4       ;PUSH Bytes
SRP1            4          ;Set Reference Point 1
SRP2            7          ;Set Reference Point 2
                           #--- PUSHB_3   2 17 20   ;PUSH Bytes
IP              20         ;Interpolate Point
IP              17         ;Interpolate Point
IP              2          ;Interpolate Point
                           #--- PUSHB_1   40        ;PUSH Bytes
SRP1            40         ;Set Reference Point 1
                           #--- PUSHB_1   5         ;PUSH Bytes
IP              5          ;Interpolate Point
                           #--- PUSHB_1   46        ;PUSH Bytes
SRP2            46         ;Set Reference Point 2
                           #--- PUSHB_3   10 19 18  ;PUSH Bytes
IP              18         ;Interpolate Point
IP              19         ;Interpolate Point
IP              10         ;Interpolate Point
                           #--- PUSHB_2   58 52     ;PUSH Bytes
SRP1            52         ;Set Reference Point 1
SRP2            58         ;Set Reference Point 2
                           #--- PUSHB_3   26 36 32  ;PUSH Bytes
IP              32         ;Interpolate Point
IP              36         ;Interpolate Point
IP              26         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E2D': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_2   14 9      ;PUSH Bytes
MIRP[min,black] estemt 14  ;Move Indirect Relative Point
                           #--- PUSHB_3   26 4 0    ;PUSH Bytes
CALL            0 4 26     ;CALL function
                           #--- PUSHB_2   19 6      ;PUSH Bytes
MIRP[min,black] estemtc 19 ;Move Indirect Relative Point
                           #--- PUSHB_5   11 30 1 26 13 ;PUSH Bytes
CALL            13 26 1 30 11 ;CALL function
                           #--- PUSHB_2   11 8      ;PUSH Bytes
MIRP[min,black] cvt_8 11   ;Move Indirect Relative Point
                           #--- PUSHB_5   5 36 1 26 13 ;PUSH Bytes
CALL            13 26 1 36 5 ;CALL function
                           #--- PUSHB_2   5 8       ;PUSH Bytes
MIRP[min,black] cvt_8 5    ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   42        ;PUSH Bytes
MDAP[rnd]       42         ;Move Direct Absolute Point
                           #--- PUSHB_1   1         ;PUSH Bytes
MDRP[rp0,rnd,white] 1          ;Move Direct Relative Point
                           #--- PUSHB_2   14 10     ;PUSH Bytes
MIRP[min,black] estemw 14  ;Move Indirect Relative Point
                           #--- PUSHB_1   39        ;PUSH Bytes
SHP[rp2]        39         ;SHift Point using reference point
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP0            14         ;Set Reference Point 0
                           #--- PUSHB_2   33 1      ;PUSH Bytes
CALL            1 33       ;CALL function
                           #--- PUSHB_5   8 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 8 ;CALL function
                           #--- PUSHB_1   8         ;PUSH Bytes
SRP0            8          ;Set Reference Point 0
                           #--- PUSHB_2   15 1      ;PUSH Bytes
CALL            1 15       ;CALL function
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   43 1      ;PUSH Bytes
CALL            1 43       ;CALL function
                           #--- PUSHB_2   14 1      ;PUSH Bytes
SRP1            1          ;Set Reference Point 1
SRP2            14         ;Set Reference Point 2
                           #--- PUSHB_1   22        ;PUSH Bytes
IP              22         ;Interpolate Point
                           #--- PUSHB_1   33        ;PUSH Bytes
SRP1            33         ;Set Reference Point 1
                           #--- PUSHB_4   5 11 30 36 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              36 30 11 5 ;Interpolate Point
                           #--- PUSHB_1   8         ;PUSH Bytes
SRP2            8          ;Set Reference Point 2
                           #--- PUSHB_2   19 26     ;PUSH Bytes
IP              26         ;Interpolate Point
IP              19         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   30 11     ;PUSH Bytes
SRP1            11         ;Set Reference Point 1
SRP2            30         ;Set Reference Point 2
                           #--- PUSHB_1   13        ;PUSH Bytes
IP              13         ;Interpolate Point
                           #--- PUSHB_1   36        ;PUSH Bytes
SRP1            36         ;Set Reference Point 1
                           #--- PUSHB_1   8         ;PUSH Bytes
IP              8          ;Interpolate Point
                           #--- PUSHB_2   19 5      ;PUSH Bytes
SRP1            5          ;Set Reference Point 1
SRP2            19         ;Set Reference Point 2
                           #--- PUSHB_2   22 23     ;PUSH Bytes
IP              23         ;Interpolate Point
IP              22         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E2E': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_2   14 9      ;PUSH Bytes
MIRP[min,black] estemt 14  ;Move Indirect Relative Point
                           #--- PUSHB_3   26 4 0    ;PUSH Bytes
CALL            0 4 26     ;CALL function
                           #--- PUSHB_1   30        ;PUSH Bytes
SHP[rp1]        30         ;SHift Point using reference point
                           #--- PUSHB_5   40 9 0 33 4 ;PUSH Bytes
CALL            4 33 0 9 40 ;CALL function
                           #--- PUSHB_5   11 46 1 26 13 ;PUSH Bytes
CALL            13 26 1 46 11 ;CALL function
                           #--- PUSHB_2   11 8      ;PUSH Bytes
MIRP[min,black] cvt_8 11   ;Move Indirect Relative Point
                           #--- PUSHB_5   5 52 1 26 13 ;PUSH Bytes
CALL            13 26 1 52 5 ;CALL function
                           #--- PUSHB_2   5 8       ;PUSH Bytes
MIRP[min,black] cvt_8 5    ;Move Indirect Relative Point
                           #--- PUSHB_5   36 20 1 26 13 ;PUSH Bytes
CALL            13 26 1 20 36 ;CALL function
                           #--- PUSHB_5   36 8 0 50 4 ;PUSH Bytes
CALL            4 50 0 8 36 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   58        ;PUSH Bytes
MDAP[rnd]       58         ;Move Direct Absolute Point
                           #--- PUSHB_1   1         ;PUSH Bytes
MDRP[rp0,rnd,white] 1          ;Move Direct Relative Point
                           #--- PUSHB_1   23        ;PUSH Bytes
SHP[rp2]        23         ;SHift Point using reference point
                           #--- PUSHB_2   14 10     ;PUSH Bytes
MIRP[min,black] estemw 14  ;Move Indirect Relative Point
                           #--- PUSHB_1   43        ;PUSH Bytes
SHP[rp2]        43         ;SHift Point using reference point
                           #--- PUSHB_2   55 10     ;PUSH Bytes
MIRP[min,black] estemw 55  ;Move Indirect Relative Point
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP0            14         ;Set Reference Point 0
                           #--- PUSHB_2   49 1      ;PUSH Bytes
CALL            1 49       ;CALL function
                           #--- PUSHB_5   8 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 8 ;CALL function
                           #--- PUSHB_1   8         ;PUSH Bytes
SRP0            8          ;Set Reference Point 0
                           #--- PUSHB_2   15 1      ;PUSH Bytes
CALL            1 15       ;CALL function
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   59 1      ;PUSH Bytes
CALL            1 59       ;CALL function
                           #--- PUSHB_2   49 14     ;PUSH Bytes
SRP1            14         ;Set Reference Point 1
SRP2            49         ;Set Reference Point 2
                           #--- PUSHB_4   5 11 46 52 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              52 46 11 5 ;Interpolate Point
                           #--- PUSHB_1   8         ;PUSH Bytes
SRP1            8          ;Set Reference Point 1
                           #--- PUSHB_4   20 26 36 40 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              40 36 26 20 ;Interpolate Point
                           #--- PUSHB_1   15        ;PUSH Bytes
SRP2            15         ;Set Reference Point 2
                           #--- PUSHB_2   18 38     ;PUSH Bytes
IP              38         ;Interpolate Point
IP              18         ;Interpolate Point
                           #--- PUSHB_1   0         ;PUSH Bytes
SRP1            0          ;Set Reference Point 1
                           #--- PUSHB_3   28 30 33  ;PUSH Bytes
IP              33         ;Interpolate Point
IP              30         ;Interpolate Point
IP              28         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   46 11     ;PUSH Bytes
SRP1            11         ;Set Reference Point 1
SRP2            46         ;Set Reference Point 2
                           #--- PUSHB_1   13        ;PUSH Bytes
IP              13         ;Interpolate Point
                           #--- PUSHB_1   52        ;PUSH Bytes
SRP1            52         ;Set Reference Point 1
                           #--- PUSHB_1   8         ;PUSH Bytes
IP              8          ;Interpolate Point
                           #--- PUSHB_2   36 20     ;PUSH Bytes
SRP1            20         ;Set Reference Point 1
SRP2            36         ;Set Reference Point 2
                           #--- PUSHB_1   18        ;PUSH Bytes
IP              18         ;Interpolate Point
                           #--- PUSHB_1   40        ;PUSH Bytes
SRP1            40         ;Set Reference Point 1
                           #--- PUSHB_2   23 33     ;PUSH Bytes
IP              33         ;Interpolate Point
IP              23         ;Interpolate Point
                           #--- PUSHB_1   26        ;PUSH Bytes
SRP2            26         ;Set Reference Point 2
                           #--- PUSHB_2   28 31     ;PUSH Bytes
IP              31         ;Interpolate Point
IP              28         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E2F': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_3   11 4 0    ;PUSH Bytes
CALL            0 4 11     ;CALL function
                           #--- PUSHB_2   30 8      ;PUSH Bytes
MIRP[min,black] cvt_8 30   ;Move Indirect Relative Point
                           #--- PUSHB_5   19 5 1 11 13 ;PUSH Bytes
CALL            13 11 1 5 19 ;CALL function
                           #--- PUSHB_2   19 9      ;PUSH Bytes
MIRP[min,black] estemt 19  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   36        ;PUSH Bytes
MDAP[rnd]       36         ;Move Direct Absolute Point
                           #--- PUSHB_1   8         ;PUSH Bytes
MDRP[rp0,rnd,white] 8          ;Move Direct Relative Point
                           #--- PUSHB_5   33 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 33 ;CALL function
                           #--- PUSHB_1   33        ;PUSH Bytes
SRP0            33         ;Set Reference Point 0
                           #--- PUSHB_2   27 1      ;PUSH Bytes
CALL            1 27       ;CALL function
                           #--- PUSHB_5   14 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 14 ;CALL function
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP0            14         ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_1   22        ;PUSH Bytes
SHP[rp2]        22         ;SHift Point using reference point
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   37 1      ;PUSH Bytes
CALL            1 37       ;CALL function
                           #--- PUSHB_2   27 33     ;PUSH Bytes
SRP1            33         ;Set Reference Point 1
SRP2            27         ;Set Reference Point 2
                           #--- PUSHB_2   11 17     ;PUSH Bytes
IP              17         ;Interpolate Point
IP              11         ;Interpolate Point
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP1            14         ;Set Reference Point 1
                           #--- PUSHB_2   5 19      ;PUSH Bytes
IP              19         ;Interpolate Point
IP              5          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   30 19     ;PUSH Bytes
SRP1            19         ;Set Reference Point 1
SRP2            30         ;Set Reference Point 2
                           #--- PUSHB_4   8 14 2 24 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              24 2 14 8  ;Interpolate Point
                           #--- PUSHB_1   11        ;PUSH Bytes
SRP1            11         ;Set Reference Point 1
                           #--- PUSHB_2   22 23     ;PUSH Bytes
IP              23         ;Interpolate Point
IP              22         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E30': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_2   11 9      ;PUSH Bytes
MIRP[min,black] estemt 11  ;Move Indirect Relative Point
                           #--- PUSHB_3   44 3 0    ;PUSH Bytes
CALL            0 3 44     ;CALL function
                           #--- PUSHB_3   36 3 0    ;PUSH Bytes
CALL            0 3 36     ;CALL function
                           #--- PUSHB_2   54 8      ;PUSH Bytes
MIRP[min,black] cvt_8 54   ;Move Indirect Relative Point
                           #--- PUSHB_5   24 6 0 36 13 ;PUSH Bytes
CALL            13 36 0 6 24 ;CALL function
                           #--- PUSHB_2   24 8      ;PUSH Bytes
MIRP[min,black] cvt_8 24   ;Move Indirect Relative Point
                           #--- PUSHB_5   41 30 0 36 13 ;PUSH Bytes
CALL            13 36 0 30 41 ;CALL function
                           #--- PUSHB_2   41 9      ;PUSH Bytes
MIRP[min,black] estemt 41  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   60        ;PUSH Bytes
MDAP[rnd]       60         ;Move Direct Absolute Point
                           #--- PUSHB_1   3         ;PUSH Bytes
MDRP[rp0,rnd,white] 3          ;Move Direct Relative Point
                           #--- PUSHB_1   33        ;PUSH Bytes
SHP[rp2]        33         ;SHift Point using reference point
                           #--- PUSHB_5   27 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 27 ;CALL function
                           #--- PUSHB_1   57        ;PUSH Bytes
SHP[rp2]        57         ;SHift Point using reference point
                           #--- PUSHB_1   27        ;PUSH Bytes
SRP0            27         ;Set Reference Point 0
                           #--- PUSHB_2   21 1      ;PUSH Bytes
CALL            1 21       ;CALL function
                           #--- PUSHB_1   51        ;PUSH Bytes
SHP[rp2]        51         ;SHift Point using reference point
                           #--- PUSHB_5   9 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 9 ;CALL function
                           #--- PUSHB_1   39        ;PUSH Bytes
SHP[rp2]        39         ;SHift Point using reference point
                           #--- PUSHB_2   61 1      ;PUSH Bytes
CALL            1 61       ;CALL function
                           #--- PUSHB_2   21 27     ;PUSH Bytes
SRP1            27         ;Set Reference Point 1
SRP2            21         ;Set Reference Point 2
                           #--- PUSHB_2   6 36      ;PUSH Bytes
IP              36         ;Interpolate Point
IP              6          ;Interpolate Point
                           #--- PUSHB_1   9         ;PUSH Bytes
SRP1            9          ;Set Reference Point 1
                           #--- PUSHB_4   0 11 30 41 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              41 30 11 0 ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   24 11     ;PUSH Bytes
SRP1            11         ;Set Reference Point 1
SRP2            24         ;Set Reference Point 2
                           #--- PUSHB_3   9 3 18    ;PUSH Bytes
IP              18         ;Interpolate Point
IP              3          ;Interpolate Point
IP              9          ;Interpolate Point
                           #--- PUSHB_1   6         ;PUSH Bytes
SRP1            6          ;Set Reference Point 1
                           #--- PUSHB_2   14 15     ;PUSH Bytes
IP              15         ;Interpolate Point
IP              14         ;Interpolate Point
                           #--- PUSHB_2   54 41     ;PUSH Bytes
SRP1            41         ;Set Reference Point 1
SRP2            54         ;Set Reference Point 2
                           #--- PUSHB_3   39 33 48  ;PUSH Bytes
IP              48         ;Interpolate Point
IP              33         ;Interpolate Point
IP              39         ;Interpolate Point
                           #--- PUSHB_1   44        ;PUSH Bytes
SRP1            44         ;Set Reference Point 1
                           #--- PUSHB_1   45        ;PUSH Bytes
IP              45         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E31': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   11 5 0    ;PUSH Bytes
CALL            0 5 11     ;CALL function
                           #--- PUSHB_2   0 9       ;PUSH Bytes
MIRP[min,black] estemt 0   ;Move Indirect Relative Point
                           #--- PUSHB_1   26        ;PUSH Bytes
MDAP[rnd]       26         ;Move Direct Absolute Point
                           #--- PUSHB_2   6 8       ;PUSH Bytes
MIRP[min,black] cvt_8 6    ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   32        ;PUSH Bytes
MDAP[rnd]       32         ;Move Direct Absolute Point
                           #--- PUSHB_1   3         ;PUSH Bytes
MDRP[rp0,rnd,white] 3          ;Move Direct Relative Point
                           #--- PUSHB_5   29 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 29 ;CALL function
                           #--- PUSHB_1   29        ;PUSH Bytes
SRP0            29         ;Set Reference Point 0
                           #--- PUSHB_2   23 1      ;PUSH Bytes
CALL            1 23       ;CALL function
                           #--- PUSHB_5   9 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 9 ;CALL function
                           #--- PUSHB_2   23 29     ;PUSH Bytes
SRP1            29         ;Set Reference Point 1
SRP2            23         ;Set Reference Point 2
                           #--- PUSHB_1   6         ;PUSH Bytes
IP              6          ;Interpolate Point
                           #--- PUSHB_1   9         ;PUSH Bytes
SRP1            9          ;Set Reference Point 1
                           #--- PUSHB_2   0 11      ;PUSH Bytes
IP              11         ;Interpolate Point
IP              0          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   26 11     ;PUSH Bytes
SRP1            11         ;Set Reference Point 1
SRP2            26         ;Set Reference Point 2
                           #--- PUSHB_4   9 3 16 20 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              20 16 3 9  ;Interpolate Point
                           #--- PUSHB_1   6         ;PUSH Bytes
SRP1            6          ;Set Reference Point 1
                           #--- PUSHB_1   15        ;PUSH Bytes
IP              15         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E32': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_3   13 4 0    ;PUSH Bytes
CALL            0 4 13     ;CALL function
                           #--- PUSHB_2   5 6       ;PUSH Bytes
MIRP[min,black] estemtc 5  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   17        ;PUSH Bytes
MDAP[rnd]       17         ;Move Direct Absolute Point
                           #--- PUSHB_1   1         ;PUSH Bytes
MDRP[rp0,rnd,white] 1          ;Move Direct Relative Point
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   18 1      ;PUSH Bytes
CALL            1 18       ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   5 1       ;PUSH Bytes
SRP1            1          ;Set Reference Point 1
SRP2            5          ;Set Reference Point 2
                           #--- PUSHB_2   8 10      ;PUSH Bytes
IP              10         ;Interpolate Point
IP              8          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E33': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   14 5 0    ;PUSH Bytes
CALL            0 5 14     ;CALL function
                           #--- PUSHB_2   2 7       ;PUSH Bytes
MIRP[min,black] cvt_7 2    ;Move Indirect Relative Point
                           #--- PUSHB_1   11        ;PUSH Bytes
MDAP[rnd]       11         ;Move Direct Absolute Point
                           #--- PUSHB_2   5 8       ;PUSH Bytes
MIRP[min,black] cvt_8 5    ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   16        ;PUSH Bytes
MDAP[rnd]       16         ;Move Direct Absolute Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   14 2      ;PUSH Bytes
SRP1            2          ;Set Reference Point 1
SRP2            14         ;Set Reference Point 2
                           #--- PUSHB_1   8         ;PUSH Bytes
IP              8          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E35': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   17 5 0    ;PUSH Bytes
CALL            0 5 17     ;CALL function
                           #--- PUSHB_2   2 7       ;PUSH Bytes
MIRP[min,black] cvt_7 2    ;Move Indirect Relative Point
                           #--- PUSHB_1   14        ;PUSH Bytes
MDAP[rnd]       14         ;Move Direct Absolute Point
                           #--- PUSHB_2   5 8       ;PUSH Bytes
MIRP[min,black] cvt_8 5    ;Move Indirect Relative Point
                           #--- PUSHB_3   5 14 10   ;PUSH Bytes
CALL            10 14 5    ;CALL function
                           #--- PUSHB_4   64 5 9 9  ;PUSH Bytes
CALL            9 9 5 64   ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   19        ;PUSH Bytes
MDAP[rnd]       19         ;Move Direct Absolute Point
                           #--- PUSHB_1   8         ;PUSH Bytes
MDRP[rp0,rnd,white] 8          ;Move Direct Relative Point
                           #--- PUSHB_5   10 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 10 ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   17 2      ;PUSH Bytes
SRP1            2          ;Set Reference Point 1
SRP2            17         ;Set Reference Point 2
                           #--- PUSHB_1   11        ;PUSH Bytes
IP              11         ;Interpolate Point
                           #--- PUSHB_2   5 14      ;PUSH Bytes
SRP1            14         ;Set Reference Point 1
SRP2            5          ;Set Reference Point 2
                           #--- PUSHB_1   8         ;PUSH Bytes
IP              8          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E36': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   24 5 0    ;PUSH Bytes
CALL            0 5 24     ;CALL function
                           #--- PUSHB_2   2 7       ;PUSH Bytes
MIRP[min,black] cvt_7 2    ;Move Indirect Relative Point
                           #--- PUSHB_3   16 5 0    ;PUSH Bytes
CALL            0 5 16     ;CALL function
                           #--- PUSHB_1   21        ;PUSH Bytes
MDAP[rnd]       21         ;Move Direct Absolute Point
                           #--- PUSHB_2   5 8       ;PUSH Bytes
MIRP[min,black] cvt_8 5    ;Move Indirect Relative Point
                           #--- PUSHB_1   32        ;PUSH Bytes
MDAP[rnd]       32         ;Move Direct Absolute Point
                           #--- PUSHB_2   10 7      ;PUSH Bytes
MIRP[min,black] cvt_7 10   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   38        ;PUSH Bytes
MDAP[rnd]       38         ;Move Direct Absolute Point
                           #--- PUSHB_1   29        ;PUSH Bytes
MDRP[rp0,rnd,white] 29         ;Move Direct Relative Point
                           #--- PUSHB_5   13 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 13 ;CALL function
                           #--- PUSHB_2   13 29     ;PUSH Bytes
SRP1            29         ;Set Reference Point 1
SRP2            13         ;Set Reference Point 2
                           #--- PUSHB_1   0         ;PUSH Bytes
IP              0          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   24 2      ;PUSH Bytes
SRP1            2          ;Set Reference Point 1
SRP2            24         ;Set Reference Point 2
                           #--- PUSHB_1   18        ;PUSH Bytes
IP              18         ;Interpolate Point
                           #--- PUSHB_2   5 21      ;PUSH Bytes
SRP1            21         ;Set Reference Point 1
SRP2            5          ;Set Reference Point 2
                           #--- PUSHB_5   7 13 26 29 35 ;PUSH Bytes
                           #--- DEPTH     #5        ;DEPTH of the stack
SLOOP           5          ;Set LOOP variable
IP              35 29 26 13 7 ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E37': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   23 5 0    ;PUSH Bytes
CALL            0 5 23     ;CALL function
                           #--- PUSHB_2   2 7       ;PUSH Bytes
MIRP[min,black] cvt_7 2    ;Move Indirect Relative Point
                           #--- PUSHB_1   20        ;PUSH Bytes
MDAP[rnd]       20         ;Move Direct Absolute Point
                           #--- PUSHB_2   6 8       ;PUSH Bytes
MIRP[min,black] cvt_8 6    ;Move Indirect Relative Point
                           #--- PUSHB_3   6 20 10   ;PUSH Bytes
CALL            10 20 6    ;CALL function
                           #--- PUSHB_4   64 6 10 9 ;PUSH Bytes
CALL            9 10 6 64  ;CALL function
                           #--- PUSHB_1   15        ;PUSH Bytes
SHP[rp2]        15         ;SHift Point using reference point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   25        ;PUSH Bytes
MDAP[rnd]       25         ;Move Direct Absolute Point
                           #--- PUSHB_1   8         ;PUSH Bytes
MDRP[rp0,rnd,white] 8          ;Move Direct Relative Point
                           #--- PUSHB_1   10        ;PUSH Bytes
SHP[rp2]        10         ;SHift Point using reference point
                           #--- PUSHB_5   12 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 12 ;CALL function
                           #--- PUSHB_1   12        ;PUSH Bytes
SRP0            12         ;Set Reference Point 0
                           #--- PUSHB_2   14 1      ;PUSH Bytes
CALL            1 14       ;CALL function
                           #--- PUSHB_5   16 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 16 ;CALL function
                           #--- PUSHB_2   14 12     ;PUSH Bytes
SRP1            12         ;Set Reference Point 1
SRP2            14         ;Set Reference Point 2
                           #--- PUSHB_1   17        ;PUSH Bytes
IP              17         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   23 2      ;PUSH Bytes
SRP1            2          ;Set Reference Point 1
SRP2            23         ;Set Reference Point 2
                           #--- PUSHB_1   17        ;PUSH Bytes
IP              17         ;Interpolate Point
                           #--- PUSHB_2   6 20      ;PUSH Bytes
SRP1            20         ;Set Reference Point 1
SRP2            6          ;Set Reference Point 2
                           #--- PUSHB_2   12 14     ;PUSH Bytes
IP              14         ;Interpolate Point
IP              12         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E38': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   4 0 0     ;PUSH Bytes
CALL            0 0 4      ;CALL function
                           #--- PUSHB_5   14 7 0 40 4 ;PUSH Bytes
CALL            4 40 0 7 14 ;CALL function
                           #--- PUSHB_3   4 14 10   ;PUSH Bytes
CALL            10 14 4    ;CALL function
                           #--- PUSHB_4   64 4 1 9  ;PUSH Bytes
CALL            9 1 4 64   ;CALL function
                           #--- PUSHB_1   20        ;PUSH Bytes
MDAP[rnd]       20         ;Move Direct Absolute Point
                           #--- PUSHB_5   10 7 0 40 4 ;PUSH Bytes
CALL            4 40 0 7 10 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   26        ;PUSH Bytes
MDAP[rnd]       26         ;Move Direct Absolute Point
                           #--- PUSHB_1   7         ;PUSH Bytes
MDRP[rp0,rnd,white] 7          ;Move Direct Relative Point
                           #--- PUSHB_5   23 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 23 ;CALL function
                           #--- PUSHB_1   23        ;PUSH Bytes
SRP0            23         ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_1   17        ;PUSH Bytes
SHP[rp2]        17         ;SHift Point using reference point
                           #--- PUSHB_5   0 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 0 ;CALL function
                           #--- PUSHB_2   1 23      ;PUSH Bytes
SRP1            23         ;Set Reference Point 1
SRP2            1          ;Set Reference Point 2
                           #--- PUSHB_2   4 10      ;PUSH Bytes
IP              10         ;Interpolate Point
IP              4          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   14 4      ;PUSH Bytes
SRP1            4          ;Set Reference Point 1
SRP2            14         ;Set Reference Point 2
                           #--- PUSHB_1   2         ;PUSH Bytes
IP              2          ;Interpolate Point
                           #--- PUSHB_1   20        ;PUSH Bytes
SRP1            20         ;Set Reference Point 1
                           #--- PUSHB_1   7         ;PUSH Bytes
IP              7          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E39': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   1         ;PUSH Bytes
MDAP[rnd]       1          ;Move Direct Absolute Point
                           #--- PUSHB_2   14 8      ;PUSH Bytes
MIRP[min,black] cvt_8 14   ;Move Indirect Relative Point
                           #--- PUSHB_1   4         ;PUSH Bytes
MDAP[rnd]       4          ;Move Direct Absolute Point
                           #--- PUSHB_5   18 7 0 40 4 ;PUSH Bytes
CALL            4 40 0 7 18 ;CALL function
                           #--- PUSHB_1   24        ;PUSH Bytes
MDAP[rnd]       24         ;Move Direct Absolute Point
                           #--- PUSHB_5   10 7 0 40 4 ;PUSH Bytes
CALL            4 40 0 7 10 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   30        ;PUSH Bytes
MDAP[rnd]       30         ;Move Direct Absolute Point
                           #--- PUSHB_1   7         ;PUSH Bytes
MDRP[rp0,rnd,white] 7          ;Move Direct Relative Point
                           #--- PUSHB_5   27 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 27 ;CALL function
                           #--- PUSHB_1   27        ;PUSH Bytes
SRP0            27         ;Set Reference Point 0
                           #--- PUSHB_2   2 1       ;PUSH Bytes
CALL            1 2        ;CALL function
                           #--- PUSHB_1   21        ;PUSH Bytes
SHP[rp2]        21         ;SHift Point using reference point
                           #--- PUSHB_5   14 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 14 ;CALL function
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP0            14         ;Set Reference Point 0
                           #--- PUSHB_2   15 1      ;PUSH Bytes
CALL            1 15       ;CALL function
                           #--- PUSHB_5   0 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 0 ;CALL function
                           #--- PUSHB_2   2 27      ;PUSH Bytes
SRP1            27         ;Set Reference Point 1
SRP2            2          ;Set Reference Point 2
                           #--- PUSHB_2   4 10      ;PUSH Bytes
IP              10         ;Interpolate Point
IP              4          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   18 14     ;PUSH Bytes
SRP1            14         ;Set Reference Point 1
SRP2            18         ;Set Reference Point 2
                           #--- PUSHB_1   2         ;PUSH Bytes
IP              2          ;Interpolate Point
                           #--- PUSHB_1   24        ;PUSH Bytes
SRP1            24         ;Set Reference Point 1
                           #--- PUSHB_1   7         ;PUSH Bytes
IP              7          ;Interpolate Point
                           #--- PUSHB_1   10        ;PUSH Bytes
SRP2            10         ;Set Reference Point 2
                           #--- PUSHB_2   16 17     ;PUSH Bytes
IP              17         ;Interpolate Point
IP              16         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E3A': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   0         ;PUSH Bytes
MDAP[rnd]       0          ;Move Direct Absolute Point
                           #--- PUSHB_5   6 6 0 23 4 ;PUSH Bytes
CALL            4 23 0 6 6 ;CALL function
                           #--- PUSHB_5   6 6 0 23 4 ;PUSH Bytes
CALL            4 23 0 6 6 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   12        ;PUSH Bytes
MDAP[rnd]       12         ;Move Direct Absolute Point
                           #--- PUSHB_1   3         ;PUSH Bytes
MDRP[rp0,rnd,white] 3          ;Move Direct Relative Point
                           #--- PUSHB_2   9 12      ;PUSH Bytes
MIRP[min,black] ecstemw 9  ;Move Indirect Relative Point
                           #--- PUSHB_2   9 12      ;PUSH Bytes
MIRP[min,black] ecstemw 9  ;Move Indirect Relative Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E3F': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   2 1 0     ;PUSH Bytes
CALL            0 1 2      ;CALL function
                           #--- PUSHB_1   21        ;PUSH Bytes
SHP[rp1]        21         ;SHift Point using reference point
                           #--- PUSHB_2   26 9      ;PUSH Bytes
MIRP[min,black] estemt 26  ;Move Indirect Relative Point
                           #--- PUSHB_1   27        ;PUSH Bytes
SHP[rp2]        27         ;SHift Point using reference point
                           #--- PUSHB_3   2 26 10   ;PUSH Bytes
CALL            10 26 2    ;CALL function
                           #--- PUSHB_4   64 2 0 9  ;PUSH Bytes
CALL            9 0 2 64   ;CALL function
                           #--- PUSHB_1   25        ;PUSH Bytes
MDAP[rnd]       25         ;Move Direct Absolute Point
                           #--- PUSHB_1   33        ;PUSH Bytes
SHP[rp1]        33         ;SHift Point using reference point
                           #--- PUSHB_2   39 9      ;PUSH Bytes
MIRP[min,black] estemt 39  ;Move Indirect Relative Point
                           #--- PUSHB_1   40        ;PUSH Bytes
SHP[rp2]        40         ;SHift Point using reference point
                           #--- PUSHB_1   38        ;PUSH Bytes
MDAP[rnd]       38         ;Move Direct Absolute Point
                           #--- PUSHB_1   46        ;PUSH Bytes
SHP[rp1]        46         ;SHift Point using reference point
                           #--- PUSHB_2   5 9       ;PUSH Bytes
MIRP[min,black] estemt 5   ;Move Indirect Relative Point
                           #--- PUSHB_1   8         ;PUSH Bytes
SHP[rp2]        8          ;SHift Point using reference point
                           #--- PUSHB_3   5 38 10   ;PUSH Bytes
CALL            10 38 5    ;CALL function
                           #--- PUSHB_4   64 5 7 9  ;PUSH Bytes
CALL            9 7 5 64   ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   49        ;PUSH Bytes
MDAP[rnd]       49         ;Move Direct Absolute Point
                           #--- PUSHB_1   3         ;PUSH Bytes
MDRP[rp0,rnd,white] 3          ;Move Direct Relative Point
                           #--- PUSHB_2   26 10     ;PUSH Bytes
MIRP[min,black] estemw 26  ;Move Indirect Relative Point
                           #--- PUSHB_1   38        ;PUSH Bytes
SHP[rp2]        38         ;SHift Point using reference point
                           #--- PUSHB_1   26        ;PUSH Bytes
SRP0            26         ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_3   5 23 36   ;PUSH Bytes
SHP[rp2]        36         ;SHift Point using reference point
SHP[rp2]        23         ;SHift Point using reference point
SHP[rp2]        5          ;SHift Point using reference point
                           #--- PUSHB_5   0 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 0 ;CALL function
                           #--- PUSHB_3   7 34 47   ;PUSH Bytes
SHP[rp2]        47         ;SHift Point using reference point
SHP[rp2]        34         ;SHift Point using reference point
SHP[rp2]        7          ;SHift Point using reference point
                           #--- PUSHB_1   0         ;PUSH Bytes
SRP0            0          ;Set Reference Point 0
                           #--- PUSHB_2   30 1      ;PUSH Bytes
CALL            1 30       ;CALL function
                           #--- PUSHB_2   18 10     ;PUSH Bytes
MIRP[min,black] estemw 18  ;Move Indirect Relative Point
                           #--- PUSHB_1   43        ;PUSH Bytes
DUP             43         ;DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
SRP1            &_DUP_2    ;Set Reference Point 1
                           #--- PUSHB_2   12 10     ;PUSH Bytes
MIRP[min,black] estemw 12  ;Move Indirect Relative Point
                           #--- PUSHB_2   50 1      ;PUSH Bytes
CALL            1 50       ;CALL function
                           #--- PUSHB_2   30 43     ;PUSH Bytes
SRP1            43         ;Set Reference Point 1
SRP2            30         ;Set Reference Point 2
                           #--- PUSHB_1   15        ;PUSH Bytes
IP              15         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   25 26     ;PUSH Bytes
SRP1            26         ;Set Reference Point 1
SRP2            25         ;Set Reference Point 2
                           #--- PUSHB_1   18        ;PUSH Bytes
IP              18         ;Interpolate Point
                           #--- PUSHB_1   39        ;PUSH Bytes
SRP1            39         ;Set Reference Point 1
                           #--- PUSHB_1   15        ;PUSH Bytes
IP              15         ;Interpolate Point
                           #--- PUSHB_1   38        ;PUSH Bytes
SRP2            38         ;Set Reference Point 2
                           #--- PUSHB_1   12        ;PUSH Bytes
IP              12         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E40': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_2   14 8      ;PUSH Bytes
MIRP[min,black] cvt_8 14   ;Move Indirect Relative Point
                           #--- PUSHB_3   4 4 0     ;PUSH Bytes
CALL            0 4 4      ;CALL function
                           #--- PUSHB_5   20 8 0 4 13 ;PUSH Bytes
CALL            13 4 0 8 20 ;CALL function
                           #--- PUSHB_2   20 8      ;PUSH Bytes
MIRP[min,black] cvt_8 20   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   26        ;PUSH Bytes
MDAP[rnd]       26         ;Move Direct Absolute Point
                           #--- PUSHB_1   3         ;PUSH Bytes
MDRP[rp0,rnd,white] 3          ;Move Direct Relative Point
                           #--- PUSHB_2   6 10      ;PUSH Bytes
MIRP[min,black] estemw 6   ;Move Indirect Relative Point
                           #--- PUSHB_1   23        ;PUSH Bytes
SHP[rp2]        23         ;SHift Point using reference point
                           #--- PUSHB_1   6         ;PUSH Bytes
SRP0            6          ;Set Reference Point 0
                           #--- PUSHB_2   17 1      ;PUSH Bytes
CALL            1 17       ;CALL function
                           #--- PUSHB_5   11 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 11 ;CALL function
                           #--- PUSHB_2   27 1      ;PUSH Bytes
CALL            1 27       ;CALL function
                           #--- PUSHB_2   17 6      ;PUSH Bytes
SRP1            6          ;Set Reference Point 1
SRP2            17         ;Set Reference Point 2
                           #--- PUSHB_4   0 8 14 20 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              20 14 8 0  ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   20 14     ;PUSH Bytes
SRP1            14         ;Set Reference Point 1
SRP2            20         ;Set Reference Point 2
                           #--- PUSHB_1   11        ;PUSH Bytes
IP              11         ;Interpolate Point
                           #--- PUSHB_1   8         ;PUSH Bytes
SRP1            8          ;Set Reference Point 1
                           #--- PUSHB_1   6         ;PUSH Bytes
IP              6          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E41': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_2   42 8      ;PUSH Bytes
MIRP[min,black] cvt_8 42   ;Move Indirect Relative Point
                           #--- PUSHB_1   48        ;PUSH Bytes
MDAP[rnd]       48         ;Move Direct Absolute Point
                           #--- PUSHB_2   36 8      ;PUSH Bytes
MIRP[min,black] cvt_8 36   ;Move Indirect Relative Point
                           #--- PUSHB_1   27        ;PUSH Bytes
MDAP[rnd]       27         ;Move Direct Absolute Point
                           #--- PUSHB_2   10 6      ;PUSH Bytes
MIRP[min,black] estemtc 10 ;Move Indirect Relative Point
                           #--- PUSHB_1   22        ;PUSH Bytes
DUP             22         ;DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
SRP1            &_DUP_2    ;Set Reference Point 1
                           #--- PUSHB_2   15 6      ;PUSH Bytes
MIRP[min,black] estemtc 15 ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   54        ;PUSH Bytes
MDAP[rnd]       54         ;Move Direct Absolute Point
                           #--- PUSHB_1   3         ;PUSH Bytes
MDRP[rp0,rnd,white] 3          ;Move Direct Relative Point
                           #--- PUSHB_2   34 10     ;PUSH Bytes
MIRP[min,black] estemw 34  ;Move Indirect Relative Point
                           #--- PUSHB_1   51        ;PUSH Bytes
SHP[rp2]        51         ;SHift Point using reference point
                           #--- PUSHB_1   34        ;PUSH Bytes
SRP0            34         ;Set Reference Point 0
                           #--- PUSHB_2   45 1      ;PUSH Bytes
CALL            1 45       ;CALL function
                           #--- PUSHB_5   39 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 39 ;CALL function
                           #--- PUSHB_2   55 1      ;PUSH Bytes
CALL            1 55       ;CALL function
                           #--- PUSHB_2   34 3      ;PUSH Bytes
SRP1            3          ;Set Reference Point 1
SRP2            34         ;Set Reference Point 2
                           #--- PUSHB_3   10 12 27  ;PUSH Bytes
IP              27         ;Interpolate Point
IP              12         ;Interpolate Point
IP              10         ;Interpolate Point
                           #--- PUSHB_1   45        ;PUSH Bytes
SRP1            45         ;Set Reference Point 1
                           #--- PUSHB_7   13 24 25 0 36 42 48 ;PUSH Bytes
                           #--- DEPTH     #7        ;DEPTH of the stack
SLOOP           7          ;Set LOOP variable
IP              48 42 36 0 25 24 13 ;Interpolate Point
                           #--- PUSHB_1   39        ;PUSH Bytes
SRP2            39         ;Set Reference Point 2
                           #--- PUSHB_2   22 15     ;PUSH Bytes
IP              15         ;Interpolate Point
IP              22         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   48 42     ;PUSH Bytes
SRP1            42         ;Set Reference Point 1
SRP2            48         ;Set Reference Point 2
                           #--- PUSHB_2   3 39      ;PUSH Bytes
IP              39         ;Interpolate Point
IP              3          ;Interpolate Point
                           #--- PUSHB_1   36        ;PUSH Bytes
SRP1            36         ;Set Reference Point 1
                           #--- PUSHB_1   34        ;PUSH Bytes
IP              34         ;Interpolate Point
                           #--- PUSHB_1   22        ;PUSH Bytes
SRP2            22         ;Set Reference Point 2
                           #--- PUSHB_2   7 4       ;PUSH Bytes
IP              4          ;Interpolate Point
IP              7          ;Interpolate Point
                           #--- PUSHB_1   27        ;PUSH Bytes
SRP1            27         ;Set Reference Point 1
                           #--- PUSHB_2   19 30     ;PUSH Bytes
IP              30         ;Interpolate Point
IP              19         ;Interpolate Point
                           #--- PUSHB_2   10 15     ;PUSH Bytes
SRP1            15         ;Set Reference Point 1
SRP2            10         ;Set Reference Point 2
                           #--- PUSHB_1   18        ;PUSH Bytes
IP              18         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E43': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_2   43 8      ;PUSH Bytes
MIRP[min,black] cvt_8 43   ;Move Indirect Relative Point
                           #--- PUSHB_3   20 4 0    ;PUSH Bytes
CALL            0 4 20     ;CALL function
                           #--- PUSHB_2   55 8      ;PUSH Bytes
MIRP[min,black] cvt_8 55   ;Move Indirect Relative Point
                           #--- PUSHB_3   31 4 0    ;PUSH Bytes
CALL            0 4 31     ;CALL function
                           #--- PUSHB_5   49 37 0 55 13 ;PUSH Bytes
CALL            13 55 0 37 49 ;CALL function
                           #--- PUSHB_2   49 8      ;PUSH Bytes
MIRP[min,black] cvt_8 49   ;Move Indirect Relative Point
                           #--- PUSHB_1   12        ;PUSH Bytes
MDAP[rnd]       12         ;Move Direct Absolute Point
                           #--- PUSHB_2   26 6      ;PUSH Bytes
MIRP[min,black] estemtc 26 ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   67        ;PUSH Bytes
MDAP[rnd]       67         ;Move Direct Absolute Point
                           #--- PUSHB_1   23        ;PUSH Bytes
MDRP[rp0,rnd,white] 23         ;Move Direct Relative Point
                           #--- PUSHB_5   64 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 64 ;CALL function
                           #--- PUSHB_1   64        ;PUSH Bytes
SRP0            64         ;Set Reference Point 0
                           #--- PUSHB_2   3 1       ;PUSH Bytes
CALL            1 3        ;CALL function
                           #--- PUSHB_2   35 10     ;PUSH Bytes
MIRP[min,black] estemw 35  ;Move Indirect Relative Point
                           #--- PUSHB_1   52        ;PUSH Bytes
SHP[rp2]        52         ;SHift Point using reference point
                           #--- PUSHB_1   58        ;PUSH Bytes
DUP             58         ;DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
SRP1            &_DUP_2    ;Set Reference Point 1
                           #--- PUSHB_5   17 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 17 ;CALL function
                           #--- PUSHB_4   9 35 3 8  ;PUSH Bytes
CALL            8 3 35 9   ;CALL function
                           #--- PUSHB_2   29 10     ;PUSH Bytes
MIRP[min,black] estemw 29  ;Move Indirect Relative Point
                           #--- PUSHB_1   35        ;PUSH Bytes
SRP0            35         ;Set Reference Point 0
                           #--- PUSHB_2   46 1      ;PUSH Bytes
CALL            1 46       ;CALL function
                           #--- PUSHB_5   40 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 40 ;CALL function
                           #--- PUSHB_2   68 1      ;PUSH Bytes
CALL            1 68       ;CALL function
                           #--- PUSHB_2   58 64     ;PUSH Bytes
SRP1            64         ;Set Reference Point 1
SRP2            58         ;Set Reference Point 2
                           #--- PUSHB_2   20 14     ;PUSH Bytes
IP              14         ;Interpolate Point
IP              20         ;Interpolate Point
                           #--- PUSHB_2   17 3      ;PUSH Bytes
SRP1            3          ;Set Reference Point 1
SRP2            17         ;Set Reference Point 2
                           #--- PUSHB_2   12 26     ;PUSH Bytes
IP              26         ;Interpolate Point
IP              12         ;Interpolate Point
                           #--- PUSHB_1   9         ;PUSH Bytes
SRP1            9          ;Set Reference Point 1
                           #--- PUSHB_1   6         ;PUSH Bytes
IP              6          ;Interpolate Point
                           #--- PUSHB_2   46 35     ;PUSH Bytes
SRP1            35         ;Set Reference Point 1
SRP2            46         ;Set Reference Point 2
                           #--- PUSHB_5   31 0 37 43 49 ;PUSH Bytes
                           #--- DEPTH     #5        ;DEPTH of the stack
SLOOP           5          ;Set LOOP variable
IP              49 43 37 0 31 ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   49 43     ;PUSH Bytes
SRP1            43         ;Set Reference Point 1
SRP2            49         ;Set Reference Point 2
                           #--- PUSHB_1   40        ;PUSH Bytes
IP              40         ;Interpolate Point
                           #--- PUSHB_1   37        ;PUSH Bytes
SRP1            37         ;Set Reference Point 1
                           #--- PUSHB_1   35        ;PUSH Bytes
IP              35         ;Interpolate Point
                           #--- PUSHB_2   55 20     ;PUSH Bytes
SRP1            20         ;Set Reference Point 1
SRP2            55         ;Set Reference Point 2
                           #--- PUSHB_2   6 7       ;PUSH Bytes
IP              7          ;Interpolate Point
IP              6          ;Interpolate Point
                           #--- PUSHB_1   12        ;PUSH Bytes
SRP1            12         ;Set Reference Point 1
                           #--- PUSHB_6   17 23 29 58 9 64 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              64 9 58 29 23 17 ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E44': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_2   36 8      ;PUSH Bytes
MIRP[min,black] cvt_8 36   ;Move Indirect Relative Point
                           #--- PUSHB_1   42        ;PUSH Bytes
MDAP[rnd]       42         ;Move Direct Absolute Point
                           #--- PUSHB_2   30 8      ;PUSH Bytes
MIRP[min,black] cvt_8 30   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   48        ;PUSH Bytes
MDAP[rnd]       48         ;Move Direct Absolute Point
                           #--- PUSHB_1   3         ;PUSH Bytes
MDRP[rp0,rnd,white] 3          ;Move Direct Relative Point
                           #--- PUSHB_2   45 10     ;PUSH Bytes
MIRP[min,black] estemw 45  ;Move Indirect Relative Point
                           #--- PUSHB_1   27        ;PUSH Bytes
SHP[rp2]        27         ;SHift Point using reference point
                           #--- PUSHB_1   45        ;PUSH Bytes
SRP0            45         ;Set Reference Point 0
                           #--- PUSHB_2   39 1      ;PUSH Bytes
CALL            1 39       ;CALL function
                           #--- PUSHB_5   33 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 33 ;CALL function
                           #--- PUSHB_2   49 1      ;PUSH Bytes
CALL            1 49       ;CALL function
                           #--- PUSHB_2   39 45     ;PUSH Bytes
SRP1            45         ;Set Reference Point 1
SRP2            39         ;Set Reference Point 2
                           #--- PUSHB_2   0 30      ;PUSH Bytes
IP              30         ;Interpolate Point
IP              0          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   42 36     ;PUSH Bytes
SRP1            36         ;Set Reference Point 1
SRP2            42         ;Set Reference Point 2
                           #--- PUSHB_2   3 33      ;PUSH Bytes
IP              33         ;Interpolate Point
IP              3          ;Interpolate Point
                           #--- PUSHB_1   30        ;PUSH Bytes
SRP1            30         ;Set Reference Point 1
                           #--- PUSHB_1   28        ;PUSH Bytes
IP              28         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E45': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   13 4 0    ;PUSH Bytes
CALL            0 4 13     ;CALL function
                           #--- PUSHB_2   5 6       ;PUSH Bytes
MIRP[min,black] estemtc 5  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   17        ;PUSH Bytes
MDAP[rnd]       17         ;Move Direct Absolute Point
                           #--- PUSHB_1   1         ;PUSH Bytes
MDRP[rp0,rnd,white] 1          ;Move Direct Relative Point
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   18 1      ;PUSH Bytes
CALL            1 18       ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E46': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   21 4 0    ;PUSH Bytes
CALL            0 4 21     ;CALL function
                           #--- PUSHB_1   23        ;PUSH Bytes
SHP[rp1]        23         ;SHift Point using reference point
                           #--- PUSHB_3   10 2 0    ;PUSH Bytes
CALL            0 2 10     ;CALL function
                           #--- PUSHB_2   32 8      ;PUSH Bytes
MIRP[min,black] cvt_8 32   ;Move Indirect Relative Point
                           #--- PUSHB_1   16        ;PUSH Bytes
MDAP[rnd]       16         ;Move Direct Absolute Point
                           #--- PUSHB_2   26 8      ;PUSH Bytes
MIRP[min,black] cvt_8 26   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   38        ;PUSH Bytes
MDAP[rnd]       38         ;Move Direct Absolute Point
                           #--- PUSHB_1   19        ;PUSH Bytes
MDRP[rp0,rnd,white] 19         ;Move Direct Relative Point
                           #--- PUSHB_5   35 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 35 ;CALL function
                           #--- PUSHB_1   35        ;PUSH Bytes
SRP0            35         ;Set Reference Point 0
                           #--- PUSHB_2   29 1      ;PUSH Bytes
CALL            1 29       ;CALL function
                           #--- PUSHB_5   13 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 13 ;CALL function
                           #--- PUSHB_1   13        ;PUSH Bytes
SRP0            13         ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   39 1      ;PUSH Bytes
CALL            1 39       ;CALL function
                           #--- PUSHB_2   29 35     ;PUSH Bytes
SRP1            35         ;Set Reference Point 1
SRP2            29         ;Set Reference Point 2
                           #--- PUSHB_5   6 10 16 21 8 ;PUSH Bytes
                           #--- DEPTH     #5        ;DEPTH of the stack
SLOOP           5          ;Set LOOP variable
IP              8 21 16 10 6 ;Interpolate Point
                           #--- PUSHB_2   1 13      ;PUSH Bytes
SRP1            13         ;Set Reference Point 1
SRP2            1          ;Set Reference Point 2
                           #--- PUSHB_2   5 22      ;PUSH Bytes
IP              22         ;Interpolate Point
IP              5          ;Interpolate Point
                           #--- PUSHB_1   0         ;PUSH Bytes
SRP1            0          ;Set Reference Point 1
                           #--- PUSHB_1   23        ;PUSH Bytes
IP              23         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   32 26     ;PUSH Bytes
SRP1            26         ;Set Reference Point 1
SRP2            32         ;Set Reference Point 2
                           #--- PUSHB_2   19 13     ;PUSH Bytes
IP              13         ;Interpolate Point
IP              19         ;Interpolate Point
                           #--- PUSHB_1   10        ;PUSH Bytes
SRP1            10         ;Set Reference Point 1
                           #--- PUSHB_2   8 5       ;PUSH Bytes
IP              5          ;Interpolate Point
IP              8          ;Interpolate Point
                           #--- PUSHB_1   21        ;PUSH Bytes
SRP2            21         ;Set Reference Point 2
                           #--- PUSHB_3   6 4 22    ;PUSH Bytes
IP              22         ;Interpolate Point
IP              4          ;Interpolate Point
IP              6          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E47': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   0         ;PUSH Bytes
MDAP[rnd]       0          ;Move Direct Absolute Point
                           #--- PUSHB_1   7         ;PUSH Bytes
SHP[rp1]        7          ;SHift Point using reference point
                           #--- PUSHB_2   43 7      ;PUSH Bytes
MIRP[min,black] cvt_7 43   ;Move Indirect Relative Point
                           #--- PUSHB_1   32        ;PUSH Bytes
SHP[rp2]        32         ;SHift Point using reference point
                           #--- PUSHB_4   3 43 0 8  ;PUSH Bytes
CALL            8 0 43 3   ;CALL function
                           #--- PUSHB_5   29 8 0 66 4 ;PUSH Bytes
CALL            4 66 0 8 29 ;CALL function
                           #--- PUSHB_1   49        ;PUSH Bytes
MDAP[rnd]       49         ;Move Direct Absolute Point
                           #--- PUSHB_5   37 7 0 40 4 ;PUSH Bytes
CALL            4 40 0 7 37 ;CALL function
                           #--- PUSHB_1   20        ;PUSH Bytes
MDAP[rnd]       20         ;Move Direct Absolute Point
                           #--- PUSHB_2   13 7      ;PUSH Bytes
MIRP[min,black] cvt_7 13   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   55        ;PUSH Bytes
MDAP[rnd]       55         ;Move Direct Absolute Point
                           #--- PUSHB_1   10        ;PUSH Bytes
MDRP[rp0,rnd,white] 10         ;Move Direct Relative Point
                           #--- PUSHB_5   23 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 23 ;CALL function
                           #--- PUSHB_1   23        ;PUSH Bytes
SRP0            23         ;Set Reference Point 0
                           #--- PUSHB_2   34 1      ;PUSH Bytes
CALL            1 34       ;CALL function
                           #--- PUSHB_5   52 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 52 ;CALL function
                           #--- PUSHB_1   52        ;PUSH Bytes
SRP0            52         ;Set Reference Point 0
                           #--- PUSHB_2   46 1      ;PUSH Bytes
CALL            1 46       ;CALL function
                           #--- PUSHB_5   40 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 40 ;CALL function
                           #--- PUSHB_2   34 23     ;PUSH Bytes
SRP1            23         ;Set Reference Point 1
SRP2            34         ;Set Reference Point 2
                           #--- PUSHB_6   5 13 14 19 7 29 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              29 7 19 14 13 5 ;Interpolate Point
                           #--- PUSHB_1   52        ;PUSH Bytes
SRP1            52         ;Set Reference Point 1
                           #--- PUSHB_2   0 32      ;PUSH Bytes
IP              32         ;Interpolate Point
IP              0          ;Interpolate Point
                           #--- PUSHB_1   46        ;PUSH Bytes
SRP2            46         ;Set Reference Point 2
                           #--- PUSHB_1   37        ;PUSH Bytes
IP              37         ;Interpolate Point
                           #--- PUSHB_1   40        ;PUSH Bytes
SRP1            40         ;Set Reference Point 1
                           #--- PUSHB_1   16        ;PUSH Bytes
IP              16         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   29 43     ;PUSH Bytes
SRP1            43         ;Set Reference Point 1
SRP2            29         ;Set Reference Point 2
                           #--- PUSHB_4   26 40 46 52 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              52 46 40 26 ;Interpolate Point
                           #--- PUSHB_2   37 49     ;PUSH Bytes
SRP1            49         ;Set Reference Point 1
SRP2            37         ;Set Reference Point 2
                           #--- PUSHB_2   23 10     ;PUSH Bytes
IP              10         ;Interpolate Point
IP              23         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E47.high': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   0         ;PUSH Bytes
MDAP[rnd]       0          ;Move Direct Absolute Point
                           #--- PUSHB_1   7         ;PUSH Bytes
SHP[rp1]        7          ;SHift Point using reference point
                           #--- PUSHB_5   43 7 0 40 4 ;PUSH Bytes
CALL            4 40 0 7 43 ;CALL function
                           #--- PUSHB_1   32        ;PUSH Bytes
SHP[rp2]        32         ;SHift Point using reference point
                           #--- PUSHB_4   3 43 0 8  ;PUSH Bytes
CALL            8 0 43 3   ;CALL function
                           #--- PUSHB_2   29 7      ;PUSH Bytes
MIRP[min,black] cvt_7 29   ;Move Indirect Relative Point
                           #--- PUSHB_1   49        ;PUSH Bytes
MDAP[rnd]       49         ;Move Direct Absolute Point
                           #--- PUSHB_5   37 7 0 24 4 ;PUSH Bytes
CALL            4 24 0 7 37 ;CALL function
                           #--- PUSHB_1   20        ;PUSH Bytes
MDAP[rnd]       20         ;Move Direct Absolute Point
                           #--- PUSHB_5   13 7 0 56 4 ;PUSH Bytes
CALL            4 56 0 7 13 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   55        ;PUSH Bytes
MDAP[rnd]       55         ;Move Direct Absolute Point
                           #--- PUSHB_1   10        ;PUSH Bytes
MDRP[rp0,rnd,white] 10         ;Move Direct Relative Point
                           #--- PUSHB_5   23 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 23 ;CALL function
                           #--- PUSHB_1   23        ;PUSH Bytes
SRP0            23         ;Set Reference Point 0
                           #--- PUSHB_2   34 1      ;PUSH Bytes
CALL            1 34       ;CALL function
                           #--- PUSHB_5   52 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 52 ;CALL function
                           #--- PUSHB_1   52        ;PUSH Bytes
SRP0            52         ;Set Reference Point 0
                           #--- PUSHB_2   46 1      ;PUSH Bytes
CALL            1 46       ;CALL function
                           #--- PUSHB_5   40 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 40 ;CALL function
                           #--- PUSHB_2   34 23     ;PUSH Bytes
SRP1            23         ;Set Reference Point 1
SRP2            34         ;Set Reference Point 2
                           #--- PUSHB_6   5 13 14 19 7 29 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              29 7 19 14 13 5 ;Interpolate Point
                           #--- PUSHB_1   52        ;PUSH Bytes
SRP1            52         ;Set Reference Point 1
                           #--- PUSHB_2   0 32      ;PUSH Bytes
IP              32         ;Interpolate Point
IP              0          ;Interpolate Point
                           #--- PUSHB_1   46        ;PUSH Bytes
SRP2            46         ;Set Reference Point 2
                           #--- PUSHB_1   37        ;PUSH Bytes
IP              37         ;Interpolate Point
                           #--- PUSHB_1   40        ;PUSH Bytes
SRP1            40         ;Set Reference Point 1
                           #--- PUSHB_1   16        ;PUSH Bytes
IP              16         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   29 43     ;PUSH Bytes
SRP1            43         ;Set Reference Point 1
SRP2            29         ;Set Reference Point 2
                           #--- PUSHB_4   26 40 46 52 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              52 46 40 26 ;Interpolate Point
                           #--- PUSHB_2   37 49     ;PUSH Bytes
SRP1            49         ;Set Reference Point 1
SRP2            37         ;Set Reference Point 2
                           #--- PUSHB_1   23        ;PUSH Bytes
IP              23         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E48': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   1         ;PUSH Bytes
MDAP[rnd]       1          ;Move Direct Absolute Point
                           #--- PUSHB_5   2 6 0 14 4 ;PUSH Bytes
CALL            4 14 0 6 2 ;CALL function
                           #--- PUSHB_5   2 6 0 14 4 ;PUSH Bytes
CALL            4 14 0 6 2 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   4         ;PUSH Bytes
MDAP[rnd]       4          ;Move Direct Absolute Point
                           #--- PUSHB_1   1         ;PUSH Bytes
MDRP[rp0,rnd,white] 1          ;Move Direct Relative Point
                           #--- PUSHB_5   0 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 0 ;CALL function
                           #--- PUSHB_5   0 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 0 ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E48.low': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   1         ;PUSH Bytes
MDAP[rnd]       1          ;Move Direct Absolute Point
                           #--- PUSHB_5   2 6 0 12 4 ;PUSH Bytes
CALL            4 12 0 6 2 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   4         ;PUSH Bytes
MDAP[rnd]       4          ;Move Direct Absolute Point
                           #--- PUSHB_1   1         ;PUSH Bytes
MDRP[rp0,rnd,white] 1          ;Move Direct Relative Point
                           #--- PUSHB_5   0 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 0 ;CALL function
                           #--- PUSHB_5   0 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 0 ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E49': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   2         ;PUSH Bytes
MDAP[rnd]       2          ;Move Direct Absolute Point
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_5   3 7 0 87 4 ;PUSH Bytes
CALL            4 87 0 7 3 ;CALL function
                           #--- PUSHB_1   18        ;PUSH Bytes
SHP[rp2]        18         ;SHift Point using reference point
                           #--- PUSHB_1   31        ;PUSH Bytes
MDAP[rnd]       31         ;Move Direct Absolute Point
                           #--- PUSHB_5   12 7 0 40 4 ;PUSH Bytes
CALL            4 40 0 7 12 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   37        ;PUSH Bytes
MDAP[rnd]       37         ;Move Direct Absolute Point
                           #--- PUSHB_1   9         ;PUSH Bytes
MDRP[rp0,rnd,white] 9          ;Move Direct Relative Point
                           #--- PUSHB_1   2         ;PUSH Bytes
SHP[rp2]        2          ;SHift Point using reference point
                           #--- PUSHB_5   34 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 34 ;CALL function
                           #--- PUSHB_1   34        ;PUSH Bytes
SRP0            34         ;Set Reference Point 0
                           #--- PUSHB_2   28 1      ;PUSH Bytes
CALL            1 28       ;CALL function
                           #--- PUSHB_5   15 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 15 ;CALL function
                           #--- PUSHB_2   28 34     ;PUSH Bytes
SRP1            34         ;Set Reference Point 1
SRP2            28         ;Set Reference Point 2
                           #--- PUSHB_4   0 12 25 31 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              31 25 12 0 ;Interpolate Point
                           #--- PUSHB_1   15        ;PUSH Bytes
SRP1            15         ;Set Reference Point 1
                           #--- PUSHB_1   18        ;PUSH Bytes
IP              18         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   31 3      ;PUSH Bytes
SRP1            3          ;Set Reference Point 1
SRP2            31         ;Set Reference Point 2
                           #--- PUSHB_6   9 15 22 25 28 34 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              34 28 25 22 15 9 ;Interpolate Point
                           #--- PUSHB_1   12        ;PUSH Bytes
SRP1            12         ;Set Reference Point 1
                           #--- PUSHB_1   21        ;PUSH Bytes
IP              21         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E49.low': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   2         ;PUSH Bytes
MDAP[rnd]       2          ;Move Direct Absolute Point
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_2   3 8       ;PUSH Bytes
MIRP[min,black] cvt_8 3    ;Move Indirect Relative Point
                           #--- PUSHB_1   18        ;PUSH Bytes
SHP[rp2]        18         ;SHift Point using reference point
                           #--- PUSHB_1   31        ;PUSH Bytes
MDAP[rnd]       31         ;Move Direct Absolute Point
                           #--- PUSHB_5   12 7 0 71 4 ;PUSH Bytes
CALL            4 71 0 7 12 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   37        ;PUSH Bytes
MDAP[rnd]       37         ;Move Direct Absolute Point
                           #--- PUSHB_1   9         ;PUSH Bytes
MDRP[rp0,rnd,white] 9          ;Move Direct Relative Point
                           #--- PUSHB_1   2         ;PUSH Bytes
SHP[rp2]        2          ;SHift Point using reference point
                           #--- PUSHB_5   34 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 34 ;CALL function
                           #--- PUSHB_1   34        ;PUSH Bytes
SRP0            34         ;Set Reference Point 0
                           #--- PUSHB_2   28 1      ;PUSH Bytes
CALL            1 28       ;CALL function
                           #--- PUSHB_5   15 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 15 ;CALL function
                           #--- PUSHB_2   28 34     ;PUSH Bytes
SRP1            34         ;Set Reference Point 1
SRP2            28         ;Set Reference Point 2
                           #--- PUSHB_4   0 12 25 31 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              31 25 12 0 ;Interpolate Point
                           #--- PUSHB_1   15        ;PUSH Bytes
SRP1            15         ;Set Reference Point 1
                           #--- PUSHB_1   18        ;PUSH Bytes
IP              18         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   31 3      ;PUSH Bytes
SRP1            3          ;Set Reference Point 1
SRP2            31         ;Set Reference Point 2
                           #--- PUSHB_6   9 15 22 25 28 34 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              34 28 25 22 15 9 ;Interpolate Point
                           #--- PUSHB_1   12        ;PUSH Bytes
SRP1            12         ;Set Reference Point 1
                           #--- PUSHB_1   21        ;PUSH Bytes
IP              21         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E4A': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   18        ;PUSH Bytes
MDAP[rnd]       18         ;Move Direct Absolute Point
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_5   41 7 0 40 4 ;PUSH Bytes
CALL            4 40 0 7 41 ;CALL function
                           #--- PUSHB_1   32        ;PUSH Bytes
SHP[rp2]        32         ;SHift Point using reference point
                           #--- PUSHB_1   47        ;PUSH Bytes
MDAP[rnd]       47         ;Move Direct Absolute Point
                           #--- PUSHB_5   12 7 0 40 4 ;PUSH Bytes
CALL            4 40 0 7 12 ;CALL function
                           #--- PUSHB_1   36        ;PUSH Bytes
MDAP[rnd]       36         ;Move Direct Absolute Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   53        ;PUSH Bytes
MDAP[rnd]       53         ;Move Direct Absolute Point
                           #--- PUSHB_1   21        ;PUSH Bytes
MDRP[rp0,rnd,white] 21         ;Move Direct Relative Point
                           #--- PUSHB_5   50 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 50 ;CALL function
                           #--- PUSHB_1   50        ;PUSH Bytes
SRP0            50         ;Set Reference Point 0
                           #--- PUSHB_2   44 1      ;PUSH Bytes
CALL            1 44       ;CALL function
                           #--- PUSHB_5   15 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 15 ;CALL function
                           #--- PUSHB_1   15        ;PUSH Bytes
SRP0            15         ;Set Reference Point 0
                           #--- PUSHB_2   4 1       ;PUSH Bytes
CALL            1 4        ;CALL function
                           #--- PUSHB_5   29 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 29 ;CALL function
                           #--- PUSHB_1   29        ;PUSH Bytes
SRP0            29         ;Set Reference Point 0
                           #--- PUSHB_2   37 1      ;PUSH Bytes
CALL            1 37       ;CALL function
                           #--- PUSHB_1   54        ;PUSH Bytes
SMD             54         ;Set Minimum Distance
                           #--- PUSHB_1   38        ;PUSH Bytes
SMD             38         ;Set Minimum Distance
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   36 37     ;PUSH Bytes
MDAP[no-rnd]    37         ;Move Direct Absolute Point
MDRP[min,black] 36         ;Move Direct Relative Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   37 36     ;PUSH Bytes
MDAP[no-rnd]    36         ;Move Direct Absolute Point
MDRP[min,black] 37         ;Move Direct Relative Point
                           #--- PUSHB_1   54        ;PUSH Bytes
SMD             54         ;Set Minimum Distance
                           #--- PUSHB_2   35 36     ;PUSH Bytes
SDPVTL[orthog]  36 35      ;Set Dual Projection Vector To Line
                           #--- PUSHB_1   36        ;PUSH Bytes
SRP0            36         ;Set Reference Point 0
                           #--- PUSHB_1   35        ;PUSH Bytes
MDRP[grey]      35         ;Move Direct Relative Point
                           #--- PUSHB_1   37        ;PUSH Bytes
SRP0            37         ;Set Reference Point 0
                           #--- PUSHB_1   38        ;PUSH Bytes
MDRP[grey]      38         ;Move Direct Relative Point
SPVTCA[y-axis]             ;Set Projection Vector To Coordinate Axis
                           #--- PUSHB_2   35 38     ;PUSH Bytes
MDAP[no-rnd]    38         ;Move Direct Absolute Point
MDAP[no-rnd]    35         ;Move Direct Absolute Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   35 38     ;PUSH Bytes
MDAP[no-rnd]    38         ;Move Direct Absolute Point
MDAP[no-rnd]    35         ;Move Direct Absolute Point
                           #--- PUSHB_1   64        ;PUSH Bytes
SMD             64         ;Set Minimum Distance
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   44 50     ;PUSH Bytes
SRP1            50         ;Set Reference Point 1
SRP2            44         ;Set Reference Point 2
                           #--- PUSHB_7   8 12 18 24 41 47 10 ;PUSH Bytes
                           #--- DEPTH     #7        ;DEPTH of the stack
SLOOP           7          ;Set LOOP variable
IP              10 47 41 24 18 12 8 ;Interpolate Point
                           #--- PUSHB_2   4 15      ;PUSH Bytes
SRP1            15         ;Set Reference Point 1
SRP2            4          ;Set Reference Point 2
                           #--- PUSHB_6   1 6 7 2 25 26 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              26 25 2 7 6 1 ;Interpolate Point
                           #--- PUSHB_1   29        ;PUSH Bytes
SRP1            29         ;Set Reference Point 1
                           #--- PUSHB_1   32        ;PUSH Bytes
IP              32         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   47 41     ;PUSH Bytes
SRP1            41         ;Set Reference Point 1
SRP2            47         ;Set Reference Point 2
                           #--- PUSHB_3   2 21 15   ;PUSH Bytes
IP              15         ;Interpolate Point
IP              21         ;Interpolate Point
IP              2          ;Interpolate Point
                           #--- PUSHB_1   12        ;PUSH Bytes
SRP1            12         ;Set Reference Point 1
                           #--- PUSHB_3   4 7 29    ;PUSH Bytes
IP              29         ;Interpolate Point
IP              7          ;Interpolate Point
IP              4          ;Interpolate Point
                           #--- PUSHB_1   36        ;PUSH Bytes
SRP2            36         ;Set Reference Point 2
                           #--- PUSHB_3   6 25 8    ;PUSH Bytes
IP              8          ;Interpolate Point
IP              25         ;Interpolate Point
IP              6          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E4A.low': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   18        ;PUSH Bytes
MDAP[rnd]       18         ;Move Direct Absolute Point
                           #--- PUSHB_1   0         ;PUSH Bytes
SHP[rp1]        0          ;SHift Point using reference point
                           #--- PUSHB_5   41 7 0 56 4 ;PUSH Bytes
CALL            4 56 0 7 41 ;CALL function
                           #--- PUSHB_1   32        ;PUSH Bytes
SHP[rp2]        32         ;SHift Point using reference point
                           #--- PUSHB_1   47        ;PUSH Bytes
MDAP[rnd]       47         ;Move Direct Absolute Point
                           #--- PUSHB_5   12 7 0 56 4 ;PUSH Bytes
CALL            4 56 0 7 12 ;CALL function
                           #--- PUSHB_1   36        ;PUSH Bytes
MDAP[rnd]       36         ;Move Direct Absolute Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   53        ;PUSH Bytes
MDAP[rnd]       53         ;Move Direct Absolute Point
                           #--- PUSHB_1   21        ;PUSH Bytes
MDRP[rp0,rnd,white] 21         ;Move Direct Relative Point
                           #--- PUSHB_5   50 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 50 ;CALL function
                           #--- PUSHB_1   50        ;PUSH Bytes
SRP0            50         ;Set Reference Point 0
                           #--- PUSHB_2   44 1      ;PUSH Bytes
CALL            1 44       ;CALL function
                           #--- PUSHB_5   15 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 15 ;CALL function
                           #--- PUSHB_1   15        ;PUSH Bytes
SRP0            15         ;Set Reference Point 0
                           #--- PUSHB_2   4 1       ;PUSH Bytes
CALL            1 4        ;CALL function
                           #--- PUSHB_5   29 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 29 ;CALL function
                           #--- PUSHB_1   29        ;PUSH Bytes
SRP0            29         ;Set Reference Point 0
                           #--- PUSHB_2   37 1      ;PUSH Bytes
CALL            1 37       ;CALL function
                           #--- PUSHB_1   54        ;PUSH Bytes
SMD             54         ;Set Minimum Distance
                           #--- PUSHB_1   38        ;PUSH Bytes
SMD             38         ;Set Minimum Distance
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   36 37     ;PUSH Bytes
MDAP[no-rnd]    37         ;Move Direct Absolute Point
MDRP[min,black] 36         ;Move Direct Relative Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   37 36     ;PUSH Bytes
MDAP[no-rnd]    36         ;Move Direct Absolute Point
MDRP[min,black] 37         ;Move Direct Relative Point
                           #--- PUSHB_1   54        ;PUSH Bytes
SMD             54         ;Set Minimum Distance
                           #--- PUSHB_2   35 36     ;PUSH Bytes
SDPVTL[orthog]  36 35      ;Set Dual Projection Vector To Line
                           #--- PUSHB_1   36        ;PUSH Bytes
SRP0            36         ;Set Reference Point 0
                           #--- PUSHB_1   35        ;PUSH Bytes
MDRP[grey]      35         ;Move Direct Relative Point
                           #--- PUSHB_1   37        ;PUSH Bytes
SRP0            37         ;Set Reference Point 0
                           #--- PUSHB_1   38        ;PUSH Bytes
MDRP[grey]      38         ;Move Direct Relative Point
SPVTCA[y-axis]             ;Set Projection Vector To Coordinate Axis
                           #--- PUSHB_2   35 38     ;PUSH Bytes
MDAP[no-rnd]    38         ;Move Direct Absolute Point
MDAP[no-rnd]    35         ;Move Direct Absolute Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   35 38     ;PUSH Bytes
MDAP[no-rnd]    38         ;Move Direct Absolute Point
MDAP[no-rnd]    35         ;Move Direct Absolute Point
                           #--- PUSHB_1   64        ;PUSH Bytes
SMD             64         ;Set Minimum Distance
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   44 50     ;PUSH Bytes
SRP1            50         ;Set Reference Point 1
SRP2            44         ;Set Reference Point 2
                           #--- PUSHB_6   8 12 18 24 41 47 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              47 41 24 18 12 8 ;Interpolate Point
                           #--- PUSHB_2   4 15      ;PUSH Bytes
SRP1            15         ;Set Reference Point 1
SRP2            4          ;Set Reference Point 2
                           #--- PUSHB_5   1 2 7 25 26 ;PUSH Bytes
                           #--- DEPTH     #5        ;DEPTH of the stack
SLOOP           5          ;Set LOOP variable
IP              26 25 7 2 1 ;Interpolate Point
                           #--- PUSHB_1   29        ;PUSH Bytes
SRP1            29         ;Set Reference Point 1
                           #--- PUSHB_1   32        ;PUSH Bytes
IP              32         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   47 41     ;PUSH Bytes
SRP1            41         ;Set Reference Point 1
SRP2            47         ;Set Reference Point 2
                           #--- PUSHB_5   2 21 15 44 50 ;PUSH Bytes
                           #--- DEPTH     #5        ;DEPTH of the stack
SLOOP           5          ;Set LOOP variable
IP              50 44 15 21 2 ;Interpolate Point
                           #--- PUSHB_1   12        ;PUSH Bytes
SRP1            12         ;Set Reference Point 1
                           #--- PUSHB_3   4 7 29    ;PUSH Bytes
IP              29         ;Interpolate Point
IP              7          ;Interpolate Point
IP              4          ;Interpolate Point
                           #--- PUSHB_1   36        ;PUSH Bytes
SRP2            36         ;Set Reference Point 2
                           #--- PUSHB_3   6 8 25    ;PUSH Bytes
IP              25         ;Interpolate Point
IP              8          ;Interpolate Point
IP              6          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E4B': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   3         ;PUSH Bytes
MDAP[rnd]       3          ;Move Direct Absolute Point
                           #--- PUSHB_1   10        ;PUSH Bytes
SHP[rp1]        10         ;SHift Point using reference point
                           #--- PUSHB_2   4 7       ;PUSH Bytes
MIRP[min,black] cvt_7 4    ;Move Indirect Relative Point
                           #--- PUSHB_1   8         ;PUSH Bytes
SHP[rp2]        8          ;SHift Point using reference point
                           #--- PUSHB_3   3 4 10    ;PUSH Bytes
CALL            10 4 3     ;CALL function
                           #--- PUSHB_4   64 3 1 9  ;PUSH Bytes
CALL            9 1 3 64   ;CALL function
                           #--- PUSHB_3   4 3 10    ;PUSH Bytes
CALL            10 3 4     ;CALL function
                           #--- PUSHB_4   64 4 6 9  ;PUSH Bytes
CALL            9 6 4 64   ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   12        ;PUSH Bytes
MDAP[rnd]       12         ;Move Direct Absolute Point
                           #--- PUSHB_1   1         ;PUSH Bytes
MDRP[rp0,rnd,white] 1          ;Move Direct Relative Point
                           #--- PUSHB_1   5         ;PUSH Bytes
SHP[rp2]        5          ;SHift Point using reference point
                           #--- PUSHB_5   0 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 0 ;CALL function
                           #--- PUSHB_1   7         ;PUSH Bytes
SHP[rp2]        7          ;SHift Point using reference point
                           #--- PUSHB_3   0 1 10    ;PUSH Bytes
CALL            10 1 0     ;CALL function
                           #--- PUSHB_4   64 0 10 9 ;PUSH Bytes
CALL            9 10 0 64  ;CALL function
                           #--- PUSHB_3   1 0 10    ;PUSH Bytes
CALL            10 0 1     ;CALL function
                           #--- PUSHB_4   64 1 3 9  ;PUSH Bytes
CALL            9 3 1 64   ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E4B.low': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   3         ;PUSH Bytes
MDAP[rnd]       3          ;Move Direct Absolute Point
                           #--- PUSHB_1   10        ;PUSH Bytes
SHP[rp1]        10         ;SHift Point using reference point
                           #--- PUSHB_5   4 8 0 66 4 ;PUSH Bytes
CALL            4 66 0 8 4 ;CALL function
                           #--- PUSHB_1   8         ;PUSH Bytes
SHP[rp2]        8          ;SHift Point using reference point
                           #--- PUSHB_3   3 4 10    ;PUSH Bytes
CALL            10 4 3     ;CALL function
                           #--- PUSHB_4   64 3 1 9  ;PUSH Bytes
CALL            9 1 3 64   ;CALL function
                           #--- PUSHB_3   4 3 10    ;PUSH Bytes
CALL            10 3 4     ;CALL function
                           #--- PUSHB_4   64 4 6 9  ;PUSH Bytes
CALL            9 6 4 64   ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   12        ;PUSH Bytes
MDAP[rnd]       12         ;Move Direct Absolute Point
                           #--- PUSHB_1   1         ;PUSH Bytes
MDRP[rp0,rnd,white] 1          ;Move Direct Relative Point
                           #--- PUSHB_1   5         ;PUSH Bytes
SHP[rp2]        5          ;SHift Point using reference point
                           #--- PUSHB_5   0 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 0 ;CALL function
                           #--- PUSHB_1   7         ;PUSH Bytes
SHP[rp2]        7          ;SHift Point using reference point
                           #--- PUSHB_3   0 1 10    ;PUSH Bytes
CALL            10 1 0     ;CALL function
                           #--- PUSHB_4   64 0 10 9 ;PUSH Bytes
CALL            9 10 0 64  ;CALL function
                           #--- PUSHB_3   1 0 10    ;PUSH Bytes
CALL            10 0 1     ;CALL function
                           #--- PUSHB_4   64 1 3 9  ;PUSH Bytes
CALL            9 3 1 64   ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E4C': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   0         ;PUSH Bytes
MDAP[rnd]       0          ;Move Direct Absolute Point
                           #--- PUSHB_5   17 7 0 40 4 ;PUSH Bytes
CALL            4 40 0 7 17 ;CALL function
                           #--- PUSHB_1   12        ;PUSH Bytes
MDAP[rnd]       12         ;Move Direct Absolute Point
                           #--- PUSHB_2   7 7       ;PUSH Bytes
MIRP[min,black] cvt_7 7    ;Move Indirect Relative Point
                           #--- PUSHB_1   7         ;PUSH Bytes
SRP0            7          ;Set Reference Point 0
                           #--- PUSHB_5   22 7 0 56 4 ;PUSH Bytes
CALL            4 56 0 7 22 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   27        ;PUSH Bytes
MDAP[rnd]       27         ;Move Direct Absolute Point
                           #--- PUSHB_1   3         ;PUSH Bytes
MDRP[rp0,rnd,white] 3          ;Move Direct Relative Point
                           #--- PUSHB_5   25 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 25 ;CALL function
                           #--- PUSHB_1   25        ;PUSH Bytes
SRP0            25         ;Set Reference Point 0
                           #--- PUSHB_2   20 1      ;PUSH Bytes
CALL            1 20       ;CALL function
                           #--- PUSHB_5   14 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 14 ;CALL function
                           #--- PUSHB_2   20 25     ;PUSH Bytes
SRP1            25         ;Set Reference Point 1
SRP2            20         ;Set Reference Point 2
                           #--- PUSHB_2   6 0       ;PUSH Bytes
IP              0          ;Interpolate Point
IP              6          ;Interpolate Point
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP1            14         ;Set Reference Point 1
                           #--- PUSHB_1   7         ;PUSH Bytes
IP              7          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   12 17     ;PUSH Bytes
SRP1            17         ;Set Reference Point 1
SRP2            12         ;Set Reference Point 2
                           #--- PUSHB_3   14 20 25  ;PUSH Bytes
IP              25         ;Interpolate Point
IP              20         ;Interpolate Point
IP              14         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E4C.low': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   12 5 0    ;PUSH Bytes
CALL            0 5 12     ;CALL function
                           #--- PUSHB_2   7 8       ;PUSH Bytes
MIRP[min,black] cvt_8 7    ;Move Indirect Relative Point
                           #--- PUSHB_1   7         ;PUSH Bytes
SRP0            7          ;Set Reference Point 0
                           #--- PUSHB_2   22 7      ;PUSH Bytes
MIRP[min,black] cvt_7 22   ;Move Indirect Relative Point
                           #--- PUSHB_1   0         ;PUSH Bytes
MDAP[rnd]       0          ;Move Direct Absolute Point
                           #--- PUSHB_5   17 7 0 71 4 ;PUSH Bytes
CALL            4 71 0 7 17 ;CALL function
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   27        ;PUSH Bytes
MDAP[rnd]       27         ;Move Direct Absolute Point
                           #--- PUSHB_1   3         ;PUSH Bytes
MDRP[rp0,rnd,white] 3          ;Move Direct Relative Point
                           #--- PUSHB_5   25 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 25 ;CALL function
                           #--- PUSHB_1   25        ;PUSH Bytes
SRP0            25         ;Set Reference Point 0
                           #--- PUSHB_2   20 1      ;PUSH Bytes
CALL            1 20       ;CALL function
                           #--- PUSHB_5   14 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 14 ;CALL function
                           #--- PUSHB_2   20 25     ;PUSH Bytes
SRP1            25         ;Set Reference Point 1
SRP2            20         ;Set Reference Point 2
                           #--- PUSHB_2   6 0       ;PUSH Bytes
IP              0          ;Interpolate Point
IP              6          ;Interpolate Point
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP1            14         ;Set Reference Point 1
                           #--- PUSHB_1   7         ;PUSH Bytes
IP              7          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   12 17     ;PUSH Bytes
SRP1            17         ;Set Reference Point 1
SRP2            12         ;Set Reference Point 2
                           #--- PUSHB_4   3 14 20 25 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              25 20 14 3 ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E4D': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   0         ;PUSH Bytes
MDAP[rnd]       0          ;Move Direct Absolute Point
                           #--- PUSHB_2   12 8      ;PUSH Bytes
MIRP[min,black] cvt_8 12   ;Move Indirect Relative Point
                           #--- PUSHB_1   18        ;PUSH Bytes
MDAP[rnd]       18         ;Move Direct Absolute Point
                           #--- PUSHB_2   6 8       ;PUSH Bytes
MIRP[min,black] cvt_8 6    ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   24        ;PUSH Bytes
MDAP[rnd]       24         ;Move Direct Absolute Point
                           #--- PUSHB_1   3         ;PUSH Bytes
MDRP[rp0,rnd,white] 3          ;Move Direct Relative Point
                           #--- PUSHB_5   21 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 21 ;CALL function
                           #--- PUSHB_1   21        ;PUSH Bytes
SRP0            21         ;Set Reference Point 0
                           #--- PUSHB_2   15 1      ;PUSH Bytes
CALL            1 15       ;CALL function
                           #--- PUSHB_5   9 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 9 ;CALL function
                           #--- PUSHB_2   15 21     ;PUSH Bytes
SRP1            21         ;Set Reference Point 1
SRP2            15         ;Set Reference Point 2
                           #--- PUSHB_2   6 0       ;PUSH Bytes
IP              0          ;Interpolate Point
IP              6          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   18 12     ;PUSH Bytes
SRP1            12         ;Set Reference Point 1
SRP2            18         ;Set Reference Point 2
                           #--- PUSHB_2   9 3       ;PUSH Bytes
IP              3          ;Interpolate Point
IP              9          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E4D.high': """

""",

    'uni0E4E': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   1         ;PUSH Bytes
MDAP[rnd]       1          ;Move Direct Absolute Point
                           #--- PUSHB_2   33 7      ;PUSH Bytes
MIRP[min,black] cvt_7 33   ;Move Indirect Relative Point
                           #--- PUSHB_1   27        ;PUSH Bytes
MDAP[rnd]       27         ;Move Direct Absolute Point
                           #--- PUSHB_2   24 7      ;PUSH Bytes
MIRP[min,black] cvt_7 24   ;Move Indirect Relative Point
                           #--- PUSHB_1   18        ;PUSH Bytes
MDAP[rnd]       18         ;Move Direct Absolute Point
                           #--- PUSHB_2   13 7      ;PUSH Bytes
MIRP[min,black] cvt_7 13   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   35        ;PUSH Bytes
MDAP[rnd]       35         ;Move Direct Absolute Point
                           #--- PUSHB_1   10        ;PUSH Bytes
MDRP[rp0,rnd,white] 10         ;Move Direct Relative Point
                           #--- PUSHB_5   21 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 21 ;CALL function
                           #--- PUSHB_3   21 10 10  ;PUSH Bytes
CALL            10 10 21   ;CALL function
                           #--- PUSHB_4   64 21 0 9 ;PUSH Bytes
CALL            9 0 21 64  ;CALL function
                           #--- PUSHB_1   15        ;PUSH Bytes
SHP[rp2]        15         ;SHift Point using reference point
                           #--- PUSHB_1   10        ;PUSH Bytes
SRP0            10         ;Set Reference Point 0
                           #--- PUSHB_1   4         ;PUSH Bytes
DUP             4          ;DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
SRP1            &_DUP_2    ;Set Reference Point 1
                           #--- PUSHB_5   30 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 30 ;CALL function
                           #--- PUSHB_2   30 10     ;PUSH Bytes
SRP1            10         ;Set Reference Point 1
SRP2            30         ;Set Reference Point 2
                           #--- PUSHB_1   7         ;PUSH Bytes
IP              7          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   24 27     ;PUSH Bytes
SRP1            27         ;Set Reference Point 1
SRP2            24         ;Set Reference Point 2
                           #--- PUSHB_1   7         ;PUSH Bytes
IP              7          ;Interpolate Point
                           #--- PUSHB_1   18        ;PUSH Bytes
SRP1            18         ;Set Reference Point 1
                           #--- PUSHB_2   10 16     ;PUSH Bytes
IP              16         ;Interpolate Point
IP              10         ;Interpolate Point
                           #--- PUSHB_1   13        ;PUSH Bytes
SRP2            13         ;Set Reference Point 2
                           #--- PUSHB_1   15        ;PUSH Bytes
IP              15         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E4F': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_2   12 6      ;PUSH Bytes
MIRP[min,black] estemtc 12 ;Move Indirect Relative Point
                           #--- PUSHB_1   24        ;PUSH Bytes
MDAP[rnd]       24         ;Move Direct Absolute Point
                           #--- PUSHB_5   30 6 0 14 4 ;PUSH Bytes
CALL            4 14 0 6 30 ;CALL function
                           #--- PUSHB_1   18        ;PUSH Bytes
MDAP[rnd]       18         ;Move Direct Absolute Point
                           #--- PUSHB_2   6 6       ;PUSH Bytes
MIRP[min,black] estemtc 6  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   36        ;PUSH Bytes
MDAP[rnd]       36         ;Move Direct Absolute Point
                           #--- PUSHB_1   3         ;PUSH Bytes
MDRP[rp0,rnd,white] 3          ;Move Direct Relative Point
                           #--- PUSHB_2   21 10     ;PUSH Bytes
MIRP[min,black] estemw 21  ;Move Indirect Relative Point
                           #--- PUSHB_1   21        ;PUSH Bytes
SRP0            21         ;Set Reference Point 0
                           #--- PUSHB_2   27 1      ;PUSH Bytes
CALL            1 27       ;CALL function
                           #--- PUSHB_5   33 12 0 20 4 ;PUSH Bytes
CALL            4 20 0 12 33 ;CALL function
                           #--- PUSHB_1   33        ;PUSH Bytes
SRP0            33         ;Set Reference Point 0
                           #--- PUSHB_2   15 1      ;PUSH Bytes
CALL            1 15       ;CALL function
                           #--- PUSHB_2   9 10      ;PUSH Bytes
MIRP[min,black] estemw 9   ;Move Indirect Relative Point
                           #--- PUSHB_2   37 1      ;PUSH Bytes
CALL            1 37       ;CALL function
                           #--- PUSHB_2   33 27     ;PUSH Bytes
SRP1            27         ;Set Reference Point 1
SRP2            33         ;Set Reference Point 2
                           #--- PUSHB_5   6 12 18 24 30 ;PUSH Bytes
                           #--- DEPTH     #5        ;DEPTH of the stack
SLOOP           5          ;Set LOOP variable
IP              30 24 18 12 6 ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   30 24     ;PUSH Bytes
SRP1            24         ;Set Reference Point 1
SRP2            30         ;Set Reference Point 2
                           #--- PUSHB_5   9 15 21 27 33 ;PUSH Bytes
                           #--- DEPTH     #5        ;DEPTH of the stack
SLOOP           5          ;Set LOOP variable
IP              33 27 21 15 9 ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E50': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_2   12 6      ;PUSH Bytes
MIRP[min,black] estemtc 12 ;Move Indirect Relative Point
                           #--- PUSHB_3   6 2 0     ;PUSH Bytes
CALL            0 2 6      ;CALL function
                           #--- PUSHB_2   18 6      ;PUSH Bytes
MIRP[min,black] estemtc 18 ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   24        ;PUSH Bytes
MDAP[rnd]       24         ;Move Direct Absolute Point
                           #--- PUSHB_1   3         ;PUSH Bytes
MDRP[rp0,rnd,white] 3          ;Move Direct Relative Point
                           #--- PUSHB_2   21 10     ;PUSH Bytes
MIRP[min,black] estemw 21  ;Move Indirect Relative Point
                           #--- PUSHB_1   21        ;PUSH Bytes
SRP0            21         ;Set Reference Point 0
                           #--- PUSHB_2   15 1      ;PUSH Bytes
CALL            1 15       ;CALL function
                           #--- PUSHB_2   9 10      ;PUSH Bytes
MIRP[min,black] estemw 9   ;Move Indirect Relative Point
                           #--- PUSHB_2   25 1      ;PUSH Bytes
CALL            1 25       ;CALL function
                           #--- PUSHB_2   15 21     ;PUSH Bytes
SRP1            21         ;Set Reference Point 1
SRP2            15         ;Set Reference Point 2
                           #--- PUSHB_2   6 0       ;PUSH Bytes
IP              0          ;Interpolate Point
IP              6          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   18 12     ;PUSH Bytes
SRP1            12         ;Set Reference Point 1
SRP2            18         ;Set Reference Point 2
                           #--- PUSHB_2   9 3       ;PUSH Bytes
IP              3          ;Interpolate Point
IP              9          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E51': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   13 1 0    ;PUSH Bytes
CALL            0 1 13     ;CALL function
                           #--- PUSHB_2   12 6      ;PUSH Bytes
MIRP[min,black] estemtc 12 ;Move Indirect Relative Point
                           #--- PUSHB_3   6 2 0     ;PUSH Bytes
CALL            0 2 6      ;CALL function
                           #--- PUSHB_2   19 6      ;PUSH Bytes
MIRP[min,black] estemtc 19 ;Move Indirect Relative Point
                           #--- PUSHB_5   0 36 12 6 13 ;PUSH Bytes
CALL            13 6 12 36 0 ;CALL function
                           #--- PUSHB_5   0 6 0 42 4 ;PUSH Bytes
CALL            4 42 0 6 0 ;CALL function
                           #--- PUSHB_5   30 42 12 6 13 ;PUSH Bytes
CALL            13 6 12 42 30 ;CALL function
                           #--- PUSHB_2   30 7      ;PUSH Bytes
MIRP[min,black] cvt_7 30   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   48        ;PUSH Bytes
MDAP[rnd]       48         ;Move Direct Absolute Point
                           #--- PUSHB_1   3         ;PUSH Bytes
MDRP[rp0,rnd,white] 3          ;Move Direct Relative Point
                           #--- PUSHB_2   22 10     ;PUSH Bytes
MIRP[min,black] estemw 22  ;Move Indirect Relative Point
                           #--- PUSHB_1   22        ;PUSH Bytes
SRP0            22         ;Set Reference Point 0
                           #--- PUSHB_2   27 1      ;PUSH Bytes
CALL            1 27       ;CALL function
                           #--- PUSHB_5   45 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 45 ;CALL function
                           #--- PUSHB_1   45        ;PUSH Bytes
SRP0            45         ;Set Reference Point 0
                           #--- PUSHB_2   39 1      ;PUSH Bytes
CALL            1 39       ;CALL function
                           #--- PUSHB_5   33 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 33 ;CALL function
                           #--- PUSHB_1   33        ;PUSH Bytes
SRP0            33         ;Set Reference Point 0
                           #--- PUSHB_2   16 1      ;PUSH Bytes
CALL            1 16       ;CALL function
                           #--- PUSHB_2   9 10      ;PUSH Bytes
MIRP[min,black] estemw 9   ;Move Indirect Relative Point
                           #--- PUSHB_3   16 9 10   ;PUSH Bytes
CALL            10 9 16    ;CALL function
                           #--- PUSHB_4   64 16 12 9 ;PUSH Bytes
CALL            9 12 16 64 ;CALL function
                           #--- PUSHB_2   49 1      ;PUSH Bytes
CALL            1 49       ;CALL function
                           #--- PUSHB_2   45 27     ;PUSH Bytes
SRP1            27         ;Set Reference Point 1
SRP2            45         ;Set Reference Point 2
                           #--- PUSHB_2   0 25      ;PUSH Bytes
IP              25         ;Interpolate Point
IP              0          ;Interpolate Point
                           #--- PUSHB_1   39        ;PUSH Bytes
SRP1            39         ;Set Reference Point 1
                           #--- PUSHB_3   6 19 30   ;PUSH Bytes
IP              30         ;Interpolate Point
IP              19         ;Interpolate Point
IP              6          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   36 0      ;PUSH Bytes
SRP1            0          ;Set Reference Point 1
SRP2            36         ;Set Reference Point 2
                           #--- PUSHB_1   25        ;PUSH Bytes
IP              25         ;Interpolate Point
                           #--- PUSHB_1   42        ;PUSH Bytes
SRP1            42         ;Set Reference Point 1
                           #--- PUSHB_6   3 16 22 9 33 27 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              27 33 9 22 16 3 ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E52': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_2   16 6      ;PUSH Bytes
MIRP[min,black] estemtc 16 ;Move Indirect Relative Point
                           #--- PUSHB_1   32        ;PUSH Bytes
MDAP[rnd]       32         ;Move Direct Absolute Point
                           #--- PUSHB_2   42 8      ;PUSH Bytes
MIRP[min,black] cvt_8 42   ;Move Indirect Relative Point
                           #--- PUSHB_1   48        ;PUSH Bytes
MDAP[rnd]       48         ;Move Direct Absolute Point
                           #--- PUSHB_2   26 8      ;PUSH Bytes
MIRP[min,black] cvt_8 26   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   54        ;PUSH Bytes
MDAP[rnd]       54         ;Move Direct Absolute Point
                           #--- PUSHB_1   4         ;PUSH Bytes
MDRP[rp0,rnd,white] 4          ;Move Direct Relative Point
                           #--- PUSHB_2   13 10     ;PUSH Bytes
MIRP[min,black] estemw 13  ;Move Indirect Relative Point
                           #--- PUSHB_1   13        ;PUSH Bytes
SRP0            13         ;Set Reference Point 0
                           #--- PUSHB_2   35 1      ;PUSH Bytes
CALL            1 35       ;CALL function
                           #--- PUSHB_5   51 10 0 30 4 ;PUSH Bytes
CALL            4 30 0 10 51 ;CALL function
                           #--- PUSHB_1   51        ;PUSH Bytes
SRP0            51         ;Set Reference Point 0
                           #--- PUSHB_2   45 1      ;PUSH Bytes
CALL            1 45       ;CALL function
                           #--- PUSHB_5   29 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 29 ;CALL function
                           #--- PUSHB_1   29        ;PUSH Bytes
SRP0            29         ;Set Reference Point 0
                           #--- PUSHB_2   17 1      ;PUSH Bytes
CALL            1 17       ;CALL function
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_2   55 1      ;PUSH Bytes
CALL            1 55       ;CALL function
                           #--- PUSHB_2   13 4      ;PUSH Bytes
SRP1            4          ;Set Reference Point 1
SRP2            13         ;Set Reference Point 2
                           #--- PUSHB_1   9         ;PUSH Bytes
IP              9          ;Interpolate Point
                           #--- PUSHB_2   45 51     ;PUSH Bytes
SRP1            51         ;Set Reference Point 1
SRP2            45         ;Set Reference Point 2
                           #--- PUSHB_4   22 32 37 24 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              24 37 32 22 ;Interpolate Point
                           #--- PUSHB_1   29        ;PUSH Bytes
SRP1            29         ;Set Reference Point 1
                           #--- PUSHB_2   21 38     ;PUSH Bytes
IP              38         ;Interpolate Point
IP              21         ;Interpolate Point
                           #--- PUSHB_1   17        ;PUSH Bytes
SRP2            17         ;Set Reference Point 2
                           #--- PUSHB_2   20 39     ;PUSH Bytes
IP              39         ;Interpolate Point
IP              20         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   42 32     ;PUSH Bytes
SRP1            32         ;Set Reference Point 1
SRP2            42         ;Set Reference Point 2
                           #--- PUSHB_2   13 4      ;PUSH Bytes
IP              4          ;Interpolate Point
IP              13         ;Interpolate Point
                           #--- PUSHB_1   48        ;PUSH Bytes
SRP1            48         ;Set Reference Point 1
                           #--- PUSHB_2   35 29     ;PUSH Bytes
IP              29         ;Interpolate Point
IP              35         ;Interpolate Point
                           #--- PUSHB_1   26        ;PUSH Bytes
SRP2            26         ;Set Reference Point 2
                           #--- PUSHB_2   24 21     ;PUSH Bytes
IP              21         ;Interpolate Point
IP              24         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E53': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_3   27 1 0    ;PUSH Bytes
CALL            0 1 27     ;CALL function
                           #--- PUSHB_2   48 8      ;PUSH Bytes
MIRP[min,black] cvt_8 48   ;Move Indirect Relative Point
                           #--- PUSHB_3   36 2 0    ;PUSH Bytes
CALL            0 2 36     ;CALL function
                           #--- PUSHB_1   42        ;PUSH Bytes
SHP[rp1]        42         ;SHift Point using reference point
                           #--- PUSHB_2   14 6      ;PUSH Bytes
MIRP[min,black] estemtc 14 ;Move Indirect Relative Point
                           #--- PUSHB_1   6         ;PUSH Bytes
SHP[rp2]        6          ;SHift Point using reference point
                           #--- PUSHB_5   54 21 27 36 13 ;PUSH Bytes
CALL            13 36 27 21 54 ;CALL function
                           #--- PUSHB_2   54 8      ;PUSH Bytes
MIRP[min,black] cvt_8 54   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   60        ;PUSH Bytes
MDAP[rnd]       60         ;Move Direct Absolute Point
                           #--- PUSHB_1   33        ;PUSH Bytes
MDRP[rp0,rnd,white] 33         ;Move Direct Relative Point
                           #--- PUSHB_2   17 10     ;PUSH Bytes
MIRP[min,black] estemw 17  ;Move Indirect Relative Point
                           #--- PUSHB_1   57        ;PUSH Bytes
SHP[rp2]        57         ;SHift Point using reference point
                           #--- PUSHB_1   17        ;PUSH Bytes
SRP0            17         ;Set Reference Point 0
                           #--- PUSHB_2   10 1      ;PUSH Bytes
CALL            1 10       ;CALL function
                           #--- PUSHB_2   9 10      ;PUSH Bytes
MIRP[min,black] estemw 9   ;Move Indirect Relative Point
                           #--- PUSHB_4   24 9 10 8 ;PUSH Bytes
CALL            8 10 9 24  ;CALL function
                           #--- PUSHB_5   51 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 51 ;CALL function
                           #--- PUSHB_1   51        ;PUSH Bytes
MDAP[rnd]       51         ;Move Direct Absolute Point
                           #--- PUSHB_5   24 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 24 ;CALL function
                           #--- PUSHB_1   9         ;PUSH Bytes
SRP0            9          ;Set Reference Point 0
                           #--- PUSHB_2   4 1       ;PUSH Bytes
CALL            1 4        ;CALL function
                           #--- PUSHB_2   45 10     ;PUSH Bytes
MIRP[min,black] estemw 45  ;Move Indirect Relative Point
                           #--- PUSHB_2   61 1      ;PUSH Bytes
CALL            1 61       ;CALL function
                           #--- PUSHB_2   51 17     ;PUSH Bytes
SRP1            17         ;Set Reference Point 1
SRP2            51         ;Set Reference Point 2
                           #--- PUSHB_4   14 21 27 36 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              36 27 21 14 ;Interpolate Point
                           #--- PUSHB_2   9 24      ;PUSH Bytes
SRP1            24         ;Set Reference Point 1
SRP2            9          ;Set Reference Point 2
                           #--- PUSHB_1   39        ;PUSH Bytes
IP              39         ;Interpolate Point
                           #--- PUSHB_1   4         ;PUSH Bytes
SRP1            4          ;Set Reference Point 1
                           #--- PUSHB_2   1 42      ;PUSH Bytes
IP              42         ;Interpolate Point
IP              1          ;Interpolate Point
                           #--- PUSHB_1   45        ;PUSH Bytes
SRP2            45         ;Set Reference Point 2
                           #--- PUSHB_1   0         ;PUSH Bytes
IP              0          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   54 48     ;PUSH Bytes
SRP1            48         ;Set Reference Point 1
SRP2            54         ;Set Reference Point 2
                           #--- PUSHB_1   24        ;PUSH Bytes
IP              24         ;Interpolate Point
                           #--- PUSHB_1   21        ;PUSH Bytes
SRP1            21         ;Set Reference Point 1
                           #--- PUSHB_1   19        ;PUSH Bytes
IP              19         ;Interpolate Point
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP2            14         ;Set Reference Point 2
                           #--- PUSHB_5   4 9 17 33 45 ;PUSH Bytes
                           #--- DEPTH     #5        ;DEPTH of the stack
SLOOP           5          ;Set LOOP variable
IP              45 33 17 9 4 ;Interpolate Point
                           #--- PUSHB_1   36        ;PUSH Bytes
SRP1            36         ;Set Reference Point 1
                           #--- PUSHB_1   39        ;PUSH Bytes
IP              39         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E54': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_3   7 1 0     ;PUSH Bytes
CALL            0 1 7      ;CALL function
                           #--- PUSHB_2   28 9      ;PUSH Bytes
MIRP[min,black] estemt 28  ;Move Indirect Relative Point
                           #--- PUSHB_3   13 2 0    ;PUSH Bytes
CALL            0 2 13     ;CALL function
                           #--- PUSHB_2   22 9      ;PUSH Bytes
MIRP[min,black] estemt 22  ;Move Indirect Relative Point
                           #--- PUSHB_5   35 51 7 13 13 ;PUSH Bytes
CALL            13 13 7 51 35 ;CALL function
                           #--- PUSHB_2   35 8      ;PUSH Bytes
MIRP[min,black] cvt_8 35   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   57        ;PUSH Bytes
MDAP[rnd]       57         ;Move Direct Absolute Point
                           #--- PUSHB_1   10        ;PUSH Bytes
MDRP[rp0,rnd,white] 10         ;Move Direct Relative Point
                           #--- PUSHB_2   25 10     ;PUSH Bytes
MIRP[min,black] estemw 25  ;Move Indirect Relative Point
                           #--- PUSHB_1   25        ;PUSH Bytes
SRP0            25         ;Set Reference Point 0
                           #--- PUSHB_2   32 1      ;PUSH Bytes
CALL            1 32       ;CALL function
                           #--- PUSHB_5   54 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 54 ;CALL function
                           #--- PUSHB_1   54        ;PUSH Bytes
SRP0            54         ;Set Reference Point 0
                           #--- PUSHB_2   48 1      ;PUSH Bytes
CALL            1 48       ;CALL function
                           #--- PUSHB_5   38 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 38 ;CALL function
                           #--- PUSHB_2   58 1      ;PUSH Bytes
CALL            1 58       ;CALL function
                           #--- PUSHB_2   32 25     ;PUSH Bytes
SRP1            25         ;Set Reference Point 1
SRP2            32         ;Set Reference Point 2
                           #--- PUSHB_4   13 22 7 28 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              28 7 22 13 ;Interpolate Point
                           #--- PUSHB_1   54        ;PUSH Bytes
SRP1            54         ;Set Reference Point 1
                           #--- PUSHB_1   30        ;PUSH Bytes
IP              30         ;Interpolate Point
                           #--- PUSHB_1   48        ;PUSH Bytes
SRP2            48         ;Set Reference Point 2
                           #--- PUSHB_5   5 4 21 14 35 ;PUSH Bytes
                           #--- DEPTH     #5        ;DEPTH of the stack
SLOOP           5          ;Set LOOP variable
IP              35 14 21 4 5 ;Interpolate Point
                           #--- PUSHB_1   38        ;PUSH Bytes
SRP1            38         ;Set Reference Point 1
                           #--- PUSHB_2   2 41      ;PUSH Bytes
IP              41         ;Interpolate Point
IP              2          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   28 0      ;PUSH Bytes
SRP1            0          ;Set Reference Point 1
SRP2            28         ;Set Reference Point 2
                           #--- PUSHB_2   2 5       ;PUSH Bytes
IP              5          ;Interpolate Point
IP              2          ;Interpolate Point
                           #--- PUSHB_1   51        ;PUSH Bytes
SRP1            51         ;Set Reference Point 1
                           #--- PUSHB_6   10 25 32 38 44 45 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              45 44 38 32 25 10 ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E55': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_3   7 1 0     ;PUSH Bytes
CALL            0 1 7      ;CALL function
                           #--- PUSHB_2   37 9      ;PUSH Bytes
MIRP[min,black] estemt 37  ;Move Indirect Relative Point
                           #--- PUSHB_3   66 2 0    ;PUSH Bytes
CALL            0 2 66     ;CALL function
                           #--- PUSHB_2   13 23     ;PUSH Bytes
SHP[rp1]        23         ;SHift Point using reference point
SHP[rp1]        13         ;SHift Point using reference point
                           #--- PUSHB_2   31 9      ;PUSH Bytes
MIRP[min,black] estemt 31  ;Move Indirect Relative Point
                           #--- PUSHB_5   44 60 7 23 13 ;PUSH Bytes
CALL            13 23 7 60 44 ;CALL function
                           #--- PUSHB_2   44 8      ;PUSH Bytes
MIRP[min,black] cvt_8 44   ;Move Indirect Relative Point
                           #--- PUSHB_1   72        ;PUSH Bytes
MDAP[rnd]       72         ;Move Direct Absolute Point
                           #--- PUSHB_2   18 8      ;PUSH Bytes
MIRP[min,black] cvt_8 18   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   78        ;PUSH Bytes
MDAP[rnd]       78         ;Move Direct Absolute Point
                           #--- PUSHB_1   10        ;PUSH Bytes
MDRP[rp0,rnd,white] 10         ;Move Direct Relative Point
                           #--- PUSHB_2   34 10     ;PUSH Bytes
MIRP[min,black] estemw 34  ;Move Indirect Relative Point
                           #--- PUSHB_1   34        ;PUSH Bytes
SRP0            34         ;Set Reference Point 0
                           #--- PUSHB_2   15 1      ;PUSH Bytes
CALL            1 15       ;CALL function
                           #--- PUSHB_5   75 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 75 ;CALL function
                           #--- PUSHB_1   75        ;PUSH Bytes
SRP0            75         ;Set Reference Point 0
                           #--- PUSHB_2   41 11     ;PUSH Bytes
CALL            11 41      ;CALL function
                           #--- PUSHB_5   63 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 63 ;CALL function
                           #--- PUSHB_1   63        ;PUSH Bytes
SRP0            63         ;Set Reference Point 0
                           #--- PUSHB_2   69 1      ;PUSH Bytes
CALL            1 69       ;CALL function
                           #--- PUSHB_5   21 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 21 ;CALL function
                           #--- PUSHB_1   21        ;PUSH Bytes
SRP0            21         ;Set Reference Point 0
                           #--- PUSHB_2   57 11     ;PUSH Bytes
CALL            11 57      ;CALL function
                           #--- PUSHB_5   47 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 47 ;CALL function
                           #--- PUSHB_2   79 1      ;PUSH Bytes
CALL            1 79       ;CALL function
                           #--- PUSHB_2   75 15     ;PUSH Bytes
SRP1            15         ;Set Reference Point 1
SRP2            75         ;Set Reference Point 2
                           #--- PUSHB_4   7 13 31 37 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              37 31 13 7 ;Interpolate Point
                           #--- PUSHB_1   63        ;PUSH Bytes
SRP1            63         ;Set Reference Point 1
                           #--- PUSHB_4   18 39 66 72 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              72 66 39 18 ;Interpolate Point
                           #--- PUSHB_2   21 69     ;PUSH Bytes
SRP1            69         ;Set Reference Point 1
SRP2            21         ;Set Reference Point 2
                           #--- PUSHB_7   5 4 23 30 44 54 60 ;PUSH Bytes
                           #--- DEPTH     #7        ;DEPTH of the stack
SLOOP           7          ;Set LOOP variable
IP              60 54 44 30 23 4 5 ;Interpolate Point
                           #--- PUSHB_1   47        ;PUSH Bytes
SRP1            47         ;Set Reference Point 1
                           #--- PUSHB_2   2 50      ;PUSH Bytes
IP              50         ;Interpolate Point
IP              2          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   37 0      ;PUSH Bytes
SRP1            0          ;Set Reference Point 1
SRP2            37         ;Set Reference Point 2
                           #--- PUSHB_2   2 5       ;PUSH Bytes
IP              5          ;Interpolate Point
IP              2          ;Interpolate Point
                           #--- PUSHB_1   60        ;PUSH Bytes
SRP1            60         ;Set Reference Point 1
                           #--- PUSHB_6   10 34 41 47 53 54 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              54 53 47 41 34 10 ;Interpolate Point
                           #--- PUSHB_2   72 66     ;PUSH Bytes
SRP1            66         ;Set Reference Point 1
SRP2            72         ;Set Reference Point 2
                           #--- PUSHB_2   21 15     ;PUSH Bytes
IP              15         ;Interpolate Point
IP              21         ;Interpolate Point
                           #--- PUSHB_1   18        ;PUSH Bytes
SRP1            18         ;Set Reference Point 1
                           #--- PUSHB_1   27        ;PUSH Bytes
IP              27         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E56': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_2   16 6      ;PUSH Bytes
MIRP[min,black] estemtc 16 ;Move Indirect Relative Point
                           #--- PUSHB_3   36 2 0    ;PUSH Bytes
CALL            0 2 36     ;CALL function
                           #--- PUSHB_2   22 6      ;PUSH Bytes
MIRP[min,black] estemtc 22 ;Move Indirect Relative Point
                           #--- PUSHB_5   8 48 0 36 13 ;PUSH Bytes
CALL            13 36 0 48 8 ;CALL function
                           #--- PUSHB_2   8 8       ;PUSH Bytes
MIRP[min,black] cvt_8 8    ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   54        ;PUSH Bytes
MDAP[rnd]       54         ;Move Direct Absolute Point
                           #--- PUSHB_1   5         ;PUSH Bytes
MDRP[rp0,rnd,white] 5          ;Move Direct Relative Point
                           #--- PUSHB_5   51 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 51 ;CALL function
                           #--- PUSHB_1   51        ;PUSH Bytes
SRP0            51         ;Set Reference Point 0
                           #--- PUSHB_2   45 1      ;PUSH Bytes
CALL            1 45       ;CALL function
                           #--- PUSHB_5   11 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 11 ;CALL function
                           #--- PUSHB_1   11        ;PUSH Bytes
SRP0            11         ;Set Reference Point 0
                           #--- PUSHB_2   19 1      ;PUSH Bytes
CALL            1 19       ;CALL function
                           #--- PUSHB_2   39 10     ;PUSH Bytes
MIRP[min,black] estemw 39  ;Move Indirect Relative Point
                           #--- PUSHB_2   55 1      ;PUSH Bytes
CALL            1 55       ;CALL function
                           #--- PUSHB_2   51 5      ;PUSH Bytes
SRP1            5          ;Set Reference Point 1
SRP2            51         ;Set Reference Point 2
                           #--- PUSHB_2   25 33     ;PUSH Bytes
IP              33         ;Interpolate Point
IP              25         ;Interpolate Point
                           #--- PUSHB_1   45        ;PUSH Bytes
SRP1            45         ;Set Reference Point 1
                           #--- PUSHB_1   8         ;PUSH Bytes
IP              8          ;Interpolate Point
                           #--- PUSHB_1   11        ;PUSH Bytes
SRP2            11         ;Set Reference Point 2
                           #--- PUSHB_1   14        ;PUSH Bytes
IP              14         ;Interpolate Point
                           #--- PUSHB_1   19        ;PUSH Bytes
SRP1            19         ;Set Reference Point 1
                           #--- PUSHB_4   0 16 22 36 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              36 22 16 0 ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   48 16     ;PUSH Bytes
SRP1            16         ;Set Reference Point 1
SRP2            48         ;Set Reference Point 2
                           #--- PUSHB_5   11 5 42 45 51 ;PUSH Bytes
                           #--- DEPTH     #5        ;DEPTH of the stack
SLOOP           5          ;Set LOOP variable
IP              51 45 42 5 11 ;Interpolate Point
                           #--- PUSHB_1   8         ;PUSH Bytes
SRP1            8          ;Set Reference Point 1
                           #--- PUSHB_2   19 39     ;PUSH Bytes
IP              39         ;Interpolate Point
IP              19         ;Interpolate Point
                           #--- PUSHB_1   22        ;PUSH Bytes
SRP2            22         ;Set Reference Point 2
                           #--- PUSHB_2   25 26     ;PUSH Bytes
IP              26         ;Interpolate Point
IP              25         ;Interpolate Point
                           #--- PUSHB_1   36        ;PUSH Bytes
SRP1            36         ;Set Reference Point 1
                           #--- PUSHB_1   33        ;PUSH Bytes
IP              33         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E57': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   28 1 0    ;PUSH Bytes
CALL            0 1 28     ;CALL function
                           #--- PUSHB_2   58 8      ;PUSH Bytes
MIRP[min,black] cvt_8 58   ;Move Indirect Relative Point
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_2   48 6      ;PUSH Bytes
MIRP[min,black] estemtc 48 ;Move Indirect Relative Point
                           #--- PUSHB_3   37 2 0    ;PUSH Bytes
CALL            0 2 37     ;CALL function
                           #--- PUSHB_1   43        ;PUSH Bytes
SHP[rp1]        43         ;SHift Point using reference point
                           #--- PUSHB_2   14 6      ;PUSH Bytes
MIRP[min,black] estemtc 14 ;Move Indirect Relative Point
                           #--- PUSHB_1   7         ;PUSH Bytes
SHP[rp2]        7          ;SHift Point using reference point
                           #--- PUSHB_3   14 37 10  ;PUSH Bytes
CALL            10 37 14   ;CALL function
                           #--- PUSHB_4   64 14 11 9 ;PUSH Bytes
CALL            9 11 14 64 ;CALL function
                           #--- PUSHB_5   64 22 28 37 13 ;PUSH Bytes
CALL            13 37 28 22 64 ;CALL function
                           #--- PUSHB_2   64 8      ;PUSH Bytes
MIRP[min,black] cvt_8 64   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   70        ;PUSH Bytes
MDAP[rnd]       70         ;Move Direct Absolute Point
                           #--- PUSHB_1   34        ;PUSH Bytes
MDRP[rp0,rnd,white] 34         ;Move Direct Relative Point
                           #--- PUSHB_2   17 10     ;PUSH Bytes
MIRP[min,black] estemw 17  ;Move Indirect Relative Point
                           #--- PUSHB_1   17        ;PUSH Bytes
SRP0            17         ;Set Reference Point 0
                           #--- PUSHB_2   11 1      ;PUSH Bytes
CALL            1 11       ;CALL function
                           #--- PUSHB_2   10 10     ;PUSH Bytes
MIRP[min,black] estemw 10  ;Move Indirect Relative Point
                           #--- PUSHB_4   61 10 11 8 ;PUSH Bytes
CALL            8 11 10 61 ;CALL function
                           #--- PUSHB_5   25 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 25 ;CALL function
                           #--- PUSHB_1   10        ;PUSH Bytes
SRP0            10         ;Set Reference Point 0
                           #--- PUSHB_2   4 1       ;PUSH Bytes
CALL            1 4        ;CALL function
                           #--- PUSHB_2   46 10     ;PUSH Bytes
MIRP[min,black] estemw 46  ;Move Indirect Relative Point
                           #--- PUSHB_1   46        ;PUSH Bytes
SRP0            46         ;Set Reference Point 0
                           #--- PUSHB_2   52 1      ;PUSH Bytes
CALL            1 52       ;CALL function
                           #--- PUSHB_2   55 10     ;PUSH Bytes
MIRP[min,black] estemw 55  ;Move Indirect Relative Point
                           #--- PUSHB_2   71 1      ;PUSH Bytes
CALL            1 71       ;CALL function
                           #--- PUSHB_2   11 17     ;PUSH Bytes
SRP1            17         ;Set Reference Point 1
SRP2            11         ;Set Reference Point 2
                           #--- PUSHB_6   22 28 37 58 64 67 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              67 64 58 37 28 22 ;Interpolate Point
                           #--- PUSHB_2   25 61     ;PUSH Bytes
SRP1            61         ;Set Reference Point 1
SRP2            25         ;Set Reference Point 2
                           #--- PUSHB_1   40        ;PUSH Bytes
IP              40         ;Interpolate Point
                           #--- PUSHB_2   4 10      ;PUSH Bytes
SRP1            10         ;Set Reference Point 1
SRP2            4          ;Set Reference Point 2
                           #--- PUSHB_3   1 2 43    ;PUSH Bytes
IP              43         ;Interpolate Point
IP              2          ;Interpolate Point
IP              1          ;Interpolate Point
                           #--- PUSHB_1   46        ;PUSH Bytes
SRP1            46         ;Set Reference Point 1
                           #--- PUSHB_1   48        ;PUSH Bytes
IP              48         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   48 58     ;PUSH Bytes
SRP1            58         ;Set Reference Point 1
SRP2            48         ;Set Reference Point 2
                           #--- PUSHB_4   25 2 61 67 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              67 61 2 25 ;Interpolate Point
                           #--- PUSHB_2   22 64     ;PUSH Bytes
SRP1            64         ;Set Reference Point 1
SRP2            22         ;Set Reference Point 2
                           #--- PUSHB_1   19        ;PUSH Bytes
IP              19         ;Interpolate Point
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP1            14         ;Set Reference Point 1
                           #--- PUSHB_4   4 17 34 46 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              46 34 17 4 ;Interpolate Point
                           #--- PUSHB_1   37        ;PUSH Bytes
SRP2            37         ;Set Reference Point 2
                           #--- PUSHB_1   40        ;PUSH Bytes
IP              40         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E58': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_3   43 1 0    ;PUSH Bytes
CALL            0 1 43     ;CALL function
                           #--- PUSHB_2   29 6      ;PUSH Bytes
MIRP[min,black] estemtc 29 ;Move Indirect Relative Point
                           #--- PUSHB_3   7 2 0     ;PUSH Bytes
CALL            0 2 7      ;CALL function
                           #--- PUSHB_2   16 6      ;PUSH Bytes
MIRP[min,black] estemtc 16 ;Move Indirect Relative Point
                           #--- PUSHB_5   48 24 43 7 13 ;PUSH Bytes
CALL            13 7 43 24 48 ;CALL function
                           #--- PUSHB_2   48 6      ;PUSH Bytes
MIRP[min,black] estemtc 48 ;Move Indirect Relative Point
                           #--- PUSHB_5   37 56 43 7 13 ;PUSH Bytes
CALL            13 7 43 56 37 ;CALL function
                           #--- PUSHB_2   37 8      ;PUSH Bytes
MIRP[min,black] cvt_8 37   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   62        ;PUSH Bytes
MDAP[rnd]       62         ;Move Direct Absolute Point
                           #--- PUSHB_1   4         ;PUSH Bytes
MDRP[rp0,rnd,white] 4          ;Move Direct Relative Point
                           #--- PUSHB_2   19 10     ;PUSH Bytes
MIRP[min,black] estemw 19  ;Move Indirect Relative Point
                           #--- PUSHB_1   19        ;PUSH Bytes
SRP0            19         ;Set Reference Point 0
                           #--- PUSHB_2   34 1      ;PUSH Bytes
CALL            1 34       ;CALL function
                           #--- PUSHB_5   59 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 59 ;CALL function
                           #--- PUSHB_1   59        ;PUSH Bytes
SRP0            59         ;Set Reference Point 0
                           #--- PUSHB_2   53 1      ;PUSH Bytes
CALL            1 53       ;CALL function
                           #--- PUSHB_5   40 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 40 ;CALL function
                           #--- PUSHB_2   63 1      ;PUSH Bytes
CALL            1 63       ;CALL function
                           #--- PUSHB_2   34 19     ;PUSH Bytes
SRP1            19         ;Set Reference Point 1
SRP2            34         ;Set Reference Point 2
                           #--- PUSHB_6   7 8 15 0 27 45 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              45 27 0 15 8 7 ;Interpolate Point
                           #--- PUSHB_1   59        ;PUSH Bytes
SRP1            59         ;Set Reference Point 1
                           #--- PUSHB_2   29 43     ;PUSH Bytes
IP              43         ;Interpolate Point
IP              29         ;Interpolate Point
                           #--- PUSHB_1   53        ;PUSH Bytes
SRP2            53         ;Set Reference Point 2
                           #--- PUSHB_2   37 31     ;PUSH Bytes
IP              31         ;Interpolate Point
IP              37         ;Interpolate Point
                           #--- PUSHB_1   40        ;PUSH Bytes
SRP1            40         ;Set Reference Point 1
                           #--- PUSHB_1   11        ;PUSH Bytes
IP              11         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   29 1      ;PUSH Bytes
SRP1            1          ;Set Reference Point 1
SRP2            29         ;Set Reference Point 2
                           #--- PUSHB_2   45 46     ;PUSH Bytes
IP              46         ;Interpolate Point
IP              45         ;Interpolate Point
                           #--- PUSHB_1   48        ;PUSH Bytes
SRP1            48         ;Set Reference Point 1
                           #--- PUSHB_3   21 22 31  ;PUSH Bytes
IP              31         ;Interpolate Point
IP              22         ;Interpolate Point
IP              21         ;Interpolate Point
                           #--- PUSHB_1   24        ;PUSH Bytes
SRP2            24         ;Set Reference Point 2
                           #--- PUSHB_8   4 19 27 34 40 50 53 59 ;PUSH Bytes
                           #--- DEPTH     #8        ;DEPTH of the stack
SLOOP           8          ;Set LOOP variable
IP              59 53 50 40 34 27 19 4 ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E59': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_3   19 1 0    ;PUSH Bytes
CALL            0 1 19     ;CALL function
                           #--- PUSHB_2   52 8      ;PUSH Bytes
MIRP[min,black] cvt_8 52   ;Move Indirect Relative Point
                           #--- PUSHB_3   28 2 0    ;PUSH Bytes
CALL            0 2 28     ;CALL function
                           #--- PUSHB_1   34        ;PUSH Bytes
SHP[rp1]        34         ;SHift Point using reference point
                           #--- PUSHB_2   5 6       ;PUSH Bytes
MIRP[min,black] estemtc 5  ;Move Indirect Relative Point
                           #--- PUSHB_1   47        ;PUSH Bytes
SHP[rp2]        47         ;SHift Point using reference point
                           #--- PUSHB_4   37 28 5 8 ;PUSH Bytes
CALL            8 5 28 37  ;CALL function
                           #--- PUSHB_2   44 9      ;PUSH Bytes
MIRP[min,black] estemt 44  ;Move Indirect Relative Point
                           #--- PUSHB_5   58 13 19 28 13 ;PUSH Bytes
CALL            13 28 19 13 58 ;CALL function
                           #--- PUSHB_2   58 8      ;PUSH Bytes
MIRP[min,black] cvt_8 58   ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   64        ;PUSH Bytes
MDAP[rnd]       64         ;Move Direct Absolute Point
                           #--- PUSHB_1   25        ;PUSH Bytes
MDRP[rp0,rnd,white] 25         ;Move Direct Relative Point
                           #--- PUSHB_2   8 10      ;PUSH Bytes
MIRP[min,black] estemw 8   ;Move Indirect Relative Point
                           #--- PUSHB_1   8         ;PUSH Bytes
SRP0            8          ;Set Reference Point 0
                           #--- PUSHB_2   55 1      ;PUSH Bytes
CALL            1 55       ;CALL function
                           #--- PUSHB_5   16 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 16 ;CALL function
                           #--- PUSHB_1   16        ;PUSH Bytes
SRP0            16         ;Set Reference Point 0
                           #--- PUSHB_2   40 1      ;PUSH Bytes
CALL            1 40       ;CALL function
                           #--- PUSHB_5   41 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 41 ;CALL function
                           #--- PUSHB_2   65 1      ;PUSH Bytes
CALL            1 65       ;CALL function
                           #--- PUSHB_2   55 8      ;PUSH Bytes
SRP1            8          ;Set Reference Point 1
SRP2            55         ;Set Reference Point 2
                           #--- PUSHB_5   5 13 19 28 61 ;PUSH Bytes
                           #--- DEPTH     #5        ;DEPTH of the stack
SLOOP           5          ;Set LOOP variable
IP              61 28 19 13 5 ;Interpolate Point
                           #--- PUSHB_2   40 16     ;PUSH Bytes
SRP1            16         ;Set Reference Point 1
SRP2            40         ;Set Reference Point 2
                           #--- PUSHB_5   1 0 31 47 49 ;PUSH Bytes
                           #--- DEPTH     #5        ;DEPTH of the stack
SLOOP           5          ;Set LOOP variable
IP              49 47 31 0 1 ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   58 52     ;PUSH Bytes
SRP1            52         ;Set Reference Point 1
SRP2            58         ;Set Reference Point 2
                           #--- PUSHB_1   16        ;PUSH Bytes
IP              16         ;Interpolate Point
                           #--- PUSHB_1   13        ;PUSH Bytes
SRP1            13         ;Set Reference Point 1
                           #--- PUSHB_1   10        ;PUSH Bytes
IP              10         ;Interpolate Point
                           #--- PUSHB_1   44        ;PUSH Bytes
SRP2            44         ;Set Reference Point 2
                           #--- PUSHB_2   8 25      ;PUSH Bytes
IP              25         ;Interpolate Point
IP              8          ;Interpolate Point
                           #--- PUSHB_1   5         ;PUSH Bytes
SRP1            5          ;Set Reference Point 1
                           #--- PUSHB_1   49        ;PUSH Bytes
IP              49         ;Interpolate Point
                           #--- PUSHB_2   28 37     ;PUSH Bytes
SRP1            37         ;Set Reference Point 1
SRP2            28         ;Set Reference Point 2
                           #--- PUSHB_1   31        ;PUSH Bytes
IP              31         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E5A': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   1 1 0     ;PUSH Bytes
CALL            0 1 1      ;CALL function
                           #--- PUSHB_1   36        ;PUSH Bytes
SHP[rp1]        36         ;SHift Point using reference point
                           #--- PUSHB_3   38 4 0    ;PUSH Bytes
CALL            0 4 38     ;CALL function
                           #--- PUSHB_1   22        ;PUSH Bytes
SHP[rp1]        22         ;SHift Point using reference point
                           #--- PUSHB_3   11 4 0    ;PUSH Bytes
CALL            0 4 11     ;CALL function
                           #--- PUSHB_2   30 8      ;PUSH Bytes
MIRP[min,black] cvt_8 30   ;Move Indirect Relative Point
                           #--- PUSHB_3   38 4 0    ;PUSH Bytes
CALL            0 4 38     ;CALL function
                           #--- PUSHB_5   19 5 1 11 13 ;PUSH Bytes
CALL            13 11 1 5 19 ;CALL function
                           #--- PUSHB_2   19 9      ;PUSH Bytes
MIRP[min,black] estemt 19  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   40        ;PUSH Bytes
MDAP[rnd]       40         ;Move Direct Absolute Point
                           #--- PUSHB_1   8         ;PUSH Bytes
MDRP[rp0,rnd,white] 8          ;Move Direct Relative Point
                           #--- PUSHB_5   33 10 0 22 4 ;PUSH Bytes
CALL            4 22 0 10 33 ;CALL function
                           #--- PUSHB_1   33        ;PUSH Bytes
SRP0            33         ;Set Reference Point 0
                           #--- PUSHB_2   27 1      ;PUSH Bytes
CALL            1 27       ;CALL function
                           #--- PUSHB_5   14 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 14 ;CALL function
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP0            14         ;Set Reference Point 0
                           #--- PUSHB_2   1 1       ;PUSH Bytes
CALL            1 1        ;CALL function
                           #--- PUSHB_1   22        ;PUSH Bytes
SHP[rp2]        22         ;SHift Point using reference point
                           #--- PUSHB_2   0 10      ;PUSH Bytes
MIRP[min,black] estemw 0   ;Move Indirect Relative Point
                           #--- PUSHB_1   0         ;PUSH Bytes
SRP0            0          ;Set Reference Point 0
                           #--- PUSHB_2   37 1      ;PUSH Bytes
CALL            1 37       ;CALL function
                           #--- PUSHB_2   36 12     ;PUSH Bytes
MIRP[min,black] ecstemw 36 ;Move Indirect Relative Point
                           #--- PUSHB_2   41 1      ;PUSH Bytes
CALL            1 41       ;CALL function
                           #--- PUSHB_2   27 33     ;PUSH Bytes
SRP1            33         ;Set Reference Point 1
SRP2            27         ;Set Reference Point 2
                           #--- PUSHB_2   11 17     ;PUSH Bytes
IP              17         ;Interpolate Point
IP              11         ;Interpolate Point
                           #--- PUSHB_1   14        ;PUSH Bytes
SRP1            14         ;Set Reference Point 1
                           #--- PUSHB_2   5 19      ;PUSH Bytes
IP              19         ;Interpolate Point
IP              5          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   30 19     ;PUSH Bytes
SRP1            19         ;Set Reference Point 1
SRP2            30         ;Set Reference Point 2
                           #--- PUSHB_4   8 14 2 24 ;PUSH Bytes
                           #--- DEPTH     #4        ;DEPTH of the stack
SLOOP           4          ;Set LOOP variable
IP              24 2 14 8  ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni0E5B': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_3   0 1 0     ;PUSH Bytes
CALL            0 1 0      ;CALL function
                           #--- PUSHB_2   30 6      ;PUSH Bytes
MIRP[min,black] estemtc 30 ;Move Indirect Relative Point
                           #--- PUSHB_1   56        ;PUSH Bytes
MDAP[rnd]       56         ;Move Direct Absolute Point
                           #--- PUSHB_2   53 9      ;PUSH Bytes
MIRP[min,black] estemt 53  ;Move Indirect Relative Point
                           #--- PUSHB_2   39 45     ;PUSH Bytes
SHP[rp2]        45         ;SHift Point using reference point
SHP[rp2]        39         ;SHift Point using reference point
                           #--- PUSHB_3   56 53 10  ;PUSH Bytes
CALL            10 53 56   ;CALL function
                           #--- PUSHB_4   64 56 68 9 ;PUSH Bytes
CALL            9 68 56 64 ;CALL function
                           #--- PUSHB_4   64 56 62 9 ;PUSH Bytes
CALL            9 62 56 64 ;CALL function
                           #--- PUSHB_3   53 56 10  ;PUSH Bytes
CALL            10 56 53   ;CALL function
                           #--- PUSHB_4   64 53 36 9 ;PUSH Bytes
CALL            9 36 53 64 ;CALL function
                           #--- PUSHB_4   64 53 42 9 ;PUSH Bytes
CALL            9 42 53 64 ;CALL function
                           #--- PUSHB_4   64 53 48 9 ;PUSH Bytes
CALL            9 48 53 64 ;CALL function
                           #--- PUSHB_1   56        ;PUSH Bytes
SRP0            56         ;Set Reference Point 0
                           #--- PUSHB_1   12        ;PUSH Bytes
DUP             12         ;DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;Move Direct Relative Point
SRP1            &_DUP_2    ;Set Reference Point 1
                           #--- PUSHB_2   74 8      ;PUSH Bytes
MIRP[min,black] cvt_8 74   ;Move Indirect Relative Point
                           #--- PUSHB_1   80        ;PUSH Bytes
MDAP[rnd]       80         ;Move Direct Absolute Point
                           #--- PUSHB_2   18 8      ;PUSH Bytes
MIRP[min,black] cvt_8 18   ;Move Indirect Relative Point
                           #--- PUSHB_1   24        ;PUSH Bytes
MDAP[rnd]       24         ;Move Direct Absolute Point
                           #--- PUSHB_2   6 6       ;PUSH Bytes
MIRP[min,black] estemtc 6  ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   86        ;PUSH Bytes
MDAP[rnd]       86         ;Move Direct Absolute Point
                           #--- PUSHB_1   3         ;PUSH Bytes
MDRP[rp0,rnd,white] 3          ;Move Direct Relative Point
                           #--- PUSHB_2   27 10     ;PUSH Bytes
MIRP[min,black] estemw 27  ;Move Indirect Relative Point
                           #--- PUSHB_1   27        ;PUSH Bytes
SRP0            27         ;Set Reference Point 0
                           #--- PUSHB_2   15 1      ;PUSH Bytes
CALL            1 15       ;CALL function
                           #--- PUSHB_5   83 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 83 ;CALL function
                           #--- PUSHB_1   83        ;PUSH Bytes
SRP0            83         ;Set Reference Point 0
                           #--- PUSHB_2   77 1      ;PUSH Bytes
CALL            1 77       ;CALL function
                           #--- PUSHB_2   9 12      ;PUSH Bytes
MIRP[min,black] ecstemw 9  ;Move Indirect Relative Point
                           #--- PUSHB_1   9         ;PUSH Bytes
SRP0            9          ;Set Reference Point 0
                           #--- PUSHB_2   34 1      ;PUSH Bytes
CALL            1 34       ;CALL function
                           #--- PUSHB_2   38 12     ;PUSH Bytes
MIRP[min,black] ecstemw 38 ;Move Indirect Relative Point
                           #--- PUSHB_2   87 1      ;PUSH Bytes
CALL            1 87       ;CALL function
                           #--- PUSHB_2   77 83     ;PUSH Bytes
SRP1            83         ;Set Reference Point 1
SRP2            77         ;Set Reference Point 2
                           #--- PUSHB_6   6 12 0 24 30 18 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              18 30 24 0 12 6 ;Interpolate Point
                           #--- PUSHB_1   9         ;PUSH Bytes
SRP1            9          ;Set Reference Point 1
                           #--- PUSHB_1   21        ;PUSH Bytes
IP              21         ;Interpolate Point
                           #--- PUSHB_1   34        ;PUSH Bytes
SRP2            34         ;Set Reference Point 2
                           #--- PUSHB_1   33        ;PUSH Bytes
IP              33         ;Interpolate Point
                           #--- PUSHB_1   38        ;PUSH Bytes
SRP1            38         ;Set Reference Point 1
                           #--- PUSHB_1   71        ;PUSH Bytes
IP              71         ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_2   53 74     ;PUSH Bytes
SRP1            74         ;Set Reference Point 1
SRP2            53         ;Set Reference Point 2
                           #--- PUSHB_8   3 27 15 59 65 71 77 83 ;PUSH Bytes
                           #--- DEPTH     #8        ;DEPTH of the stack
SLOOP           8          ;Set LOOP variable
IP              83 77 71 65 59 15 27 3 ;Interpolate Point
                           #--- PUSHB_2   18 80     ;PUSH Bytes
SRP1            80         ;Set Reference Point 1
SRP2            18         ;Set Reference Point 2
                           #--- PUSHB_6   9 21 33 34 50 51 ;PUSH Bytes
                           #--- DEPTH     #6        ;DEPTH of the stack
SLOOP           6          ;Set LOOP variable
IP              51 50 34 33 21 9 ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni200B': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   15        ;PUSH Bytes
MDAP[rnd]       15         ;Move Direct Absolute Point
                           #--- PUSHB_1   1         ;PUSH Bytes
MDRP[rp0,rnd,white] 1          ;Move Direct Relative Point
                           #--- PUSHB_5   0 10 0 13 4 ;PUSH Bytes
CALL            4 13 0 10 0 ;CALL function
                           #--- PUSHB_2   0 1       ;PUSH Bytes
SRP1            1          ;Set Reference Point 1
SRP2            0          ;Set Reference Point 2
                           #--- PUSHB_1   8         ;PUSH Bytes
IP              8          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni2010': """
                           #--- PUSHB_5   0 6 0 6 3 ;PUSH Bytes
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
MDAP[rnd]       3          ;Move Direct Absolute Point
MIRP[min,black] estemtc 0  ;Move Indirect Relative Point
MIRP[min,black] estemtc 0  ;Move Indirect Relative Point
                           #--- NPUSHB    10 5 1 2 12 0 7 4 3 1 4 ;PUSH N Bytes
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
MDAP[rnd]       4          ;Move Direct Absolute Point
CALL            1 3        ;CALL function
CALL            4 7 0 12 2 ;CALL function
CALL            1 5        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni203E': """
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   1         ;PUSH Bytes
MDAP[rnd]       1          ;Move Direct Absolute Point
                           #--- PUSHB_2   2 7       ;PUSH Bytes
MIRP[min,black] cvt_7 2    ;Move Indirect Relative Point
                           #--- PUSHB_2   2 7       ;PUSH Bytes
MIRP[min,black] cvt_7 2    ;Move Indirect Relative Point
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
                           #--- PUSHB_1   4         ;PUSH Bytes
MDAP[rnd]       4          ;Move Direct Absolute Point
                           #--- PUSHB_2   5 1       ;PUSH Bytes
CALL            1 5        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uni207F': """
                           #--- PUSHB_3   23 8 10   ;PUSH Bytes
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
MDAP[rnd]       10         ;Move Direct Absolute Point
MIRP[min,black] cvt_8 23   ;Move Indirect Relative Point
                           #--- NPUSHB    21 23 1 15 29 1 0 10 0 22 4 1 1 15 18 15 10 0 22 4 16 28 ;PUSH N Bytes
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
MDAP[rnd]       28         ;Move Direct Absolute Point
MDRP[rp0,rnd,white] 16         ;Move Direct Relative Point
CALL            4 22 0 10 15 ;CALL function
SHP[rp2]        18         ;SHift Point using reference point
SRP0            15         ;Set Reference Point 0
CALL            1 1        ;CALL function
CALL            4 22 0 10 0 ;CALL function
CALL            1 29       ;CALL function
SRP1            15         ;Set Reference Point 1
SRP2            1          ;Set Reference Point 2
IP              23         ;Interpolate Point
                           #--- PUSHB_4   17 19 23 10 ;PUSH Bytes
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
SRP1            10         ;Set Reference Point 1
SRP2            23         ;Set Reference Point 2
IP              19         ;Interpolate Point
IP              17         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uniF71B': """
                           #--- PUSHB_3   3 3 0     ;PUSH Bytes
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
CALL            0 3 3      ;CALL function
                           #--- NPUSHB    14 5 1 1 12 0 7 4 1 12 0 7 4 2 4 ;PUSH N Bytes
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
MDAP[rnd]       4          ;Move Direct Absolute Point
MDRP[rp0,rnd,white] 2          ;Move Direct Relative Point
CALL            4 7 0 12 1 ;CALL function
CALL            4 7 0 12 1 ;CALL function
CALL            1 5        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uniF71C': """
                           #--- NPUSHB    8 1 6 0 23 4 0 0 0 ;PUSH N Bytes
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
CALL            0 0 0      ;CALL function
CALL            4 23 0 6 1 ;CALL function
                           #--- NPUSHB    9 5 1 2 12 0 11 4 0 4 ;PUSH N Bytes
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
MDAP[rnd]       4          ;Move Direct Absolute Point
MDRP[rp0,rnd,white] 0          ;Move Direct Relative Point
CALL            4 11 0 12 2 ;CALL function
CALL            1 5        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'uniF71D': """
                           #--- NPUSHB    17 3 7 0 40 4 6 1 0 6 1 0 0 5 9 6 1 0 ;PUSH N Bytes
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
CALL            0 1 6      ;CALL function
MIRP[min,black] estemt 5   ;Move Indirect Relative Point
SHP[rp2]        0          ;SHift Point using reference point
CALL            0 1 6      ;CALL function
CALL            0 1 6      ;CALL function
CALL            4 40 0 7 3 ;CALL function
                           #--- NPUSHB    17 9 1 0 10 0 13 4 1 1 4 4 10 0 13 4 5 8 ;PUSH N Bytes
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
MDAP[rnd]       8          ;Move Direct Absolute Point
MDRP[rp0,rnd,white] 5          ;Move Direct Relative Point
CALL            4 13 0 10 4 ;CALL function
SRP0            4          ;Set Reference Point 0
CALL            1 1        ;CALL function
CALL            4 13 0 10 0 ;CALL function
CALL            1 9        ;CALL function
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'v': """
                           #--- PUSHB_7   4 1 3 0 0 1 0 ;PUSH Bytes
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
CALL            0 1 0      ;CALL function
CALL            0 3 1      ;CALL function
SHP[rp1]        4          ;SHift Point using reference point
                           #--- PUSHB_4   2 31 1 1  ;PUSH Bytes
                           #--- PUSHW_1   -18       ;PUSH Words
                           #--- NPUSHB    11 1 2 7 2 31 1 5 5 31 4 4 ;PUSH N Bytes
                           #--- PUSHW_1   -6        ;PUSH Words
                           #--- PUSHB_4   4 31 5 8  ;PUSH Bytes
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
MDAP[rnd]       8          ;Move Direct Absolute Point
MDRP[rp0,min,white] 5          ;Move Direct Relative Point
MIRP[rp0,min,white] estemwc 4  ;Move Indirect Relative Point
SHPIX           -6 4       ;SHift point by a PIXel amount
MDAP[rnd]       4          ;Move Direct Absolute Point
MIRP[min,black] estemwc 5  ;Move Indirect Relative Point
SRP0            5          ;Set Reference Point 0
MDRP[rp0,min,white] 1          ;Move Direct Relative Point
MIRP[min,white] estemwc 2  ;Move Indirect Relative Point
SRP1            7          ;Set Reference Point 1
SRP2            2          ;Set Reference Point 2
IP              1          ;Interpolate Point
SHPIX           -18 1      ;SHift point by a PIXel amount
MDAP[rnd]       1          ;Move Direct Absolute Point
MIRP[min,black] estemwc 2  ;Move Indirect Relative Point
                           #--- PUSHB_3   3 1 0     ;PUSH Bytes
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
SRP1            0          ;Set Reference Point 1
SRP2            1          ;Set Reference Point 2
IP              3          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'w': """
                           #--- NPUSHB    9 5 7 1 3 0 10 0 1 0 ;PUSH N Bytes
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
CALL            0 1 0      ;CALL function
SHP[rp1]        10         ;SHift Point using reference point
CALL            0 3 1      ;CALL function
SHP[rp1]        7          ;SHift Point using reference point
SHP[rp1]        5          ;SHift Point using reference point
                           #--- NPUSHB    10 5 9 4 4 7 1 2 31 1 1 ;PUSH N Bytes
                           #--- PUSHW_1   -18       ;PUSH Words
                           #--- NPUSHB    11 1 2 14 2 31 1 8 8 31 7 7 ;PUSH N Bytes
                           #--- PUSHW_1   -6        ;PUSH Words
                           #--- PUSHB_4   7 31 8 15 ;PUSH Bytes
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
MDAP[rnd]       15         ;Move Direct Absolute Point
MDRP[rp0,min,white] 8          ;Move Direct Relative Point
MIRP[rp0,min,white] estemwc 7  ;Move Indirect Relative Point
SHPIX           -6 7       ;SHift point by a PIXel amount
MDAP[rnd]       7          ;Move Direct Absolute Point
MIRP[min,black] estemwc 8  ;Move Indirect Relative Point
SRP0            8          ;Set Reference Point 0
MDRP[rp0,min,white] 1          ;Move Direct Relative Point
MIRP[min,white] estemwc 2  ;Move Indirect Relative Point
SRP1            14         ;Set Reference Point 1
SRP2            2          ;Set Reference Point 2
IP              1          ;Interpolate Point
SHPIX           -18 1      ;SHift point by a PIXel amount
MDAP[rnd]       1          ;Move Direct Absolute Point
MIRP[min,black] estemwc 2  ;Move Indirect Relative Point
SRP1            1          ;Set Reference Point 1
SRP2            7          ;Set Reference Point 2
IP              4          ;Interpolate Point
MDAP[rnd]       4          ;Move Direct Absolute Point
MIRP[min,black] estemt 5   ;Move Indirect Relative Point
                           #--- PUSHB_3   3 1 0     ;PUSH Bytes
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
SRP1            0          ;Set Reference Point 1
SRP2            1          ;Set Reference Point 2
IP              3          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'x': """
                           #--- NPUSHB    8 1 10 3 0 4 8 1 0 ;PUSH N Bytes
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
CALL            0 1 8      ;CALL function
SHP[rp1]        4          ;SHift Point using reference point
CALL            0 3 10     ;CALL function
SHP[rp1]        1          ;SHift Point using reference point
                           #--- PUSHB_4   7 31 8 8  ;PUSH Bytes
                           #--- PUSHW_1   -18       ;PUSH Words
                           #--- NPUSHB    11 8 7 12 7 31 8 4 4 31 5 5 ;PUSH N Bytes
                           #--- PUSHW_1   -6        ;PUSH Words
                           #--- PUSHB_4   5 31 4 13 ;PUSH Bytes
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
MDAP[rnd]       13         ;Move Direct Absolute Point
MDRP[rp0,min,white] 4          ;Move Direct Relative Point
MIRP[rp0,min,white] estemwc 5  ;Move Indirect Relative Point
SHPIX           -6 5       ;SHift point by a PIXel amount
MDAP[rnd]       5          ;Move Direct Absolute Point
MIRP[min,black] estemwc 4  ;Move Indirect Relative Point
SRP0            4          ;Set Reference Point 0
MDRP[rp0,min,white] 8          ;Move Direct Relative Point
MIRP[min,white] estemwc 7  ;Move Indirect Relative Point
SRP1            12         ;Set Reference Point 1
SRP2            7          ;Set Reference Point 2
IP              8          ;Interpolate Point
SHPIX           -18 8      ;SHift point by a PIXel amount
MDAP[rnd]       8          ;Move Direct Absolute Point
MIRP[min,black] estemwc 7  ;Move Indirect Relative Point
                           #--- PUSHB_4   0 6 10 8  ;PUSH Bytes
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
SRP1            8          ;Set Reference Point 1
SRP2            10         ;Set Reference Point 2
IP              6          ;Interpolate Point
IP              0          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'y': """
                           #--- NPUSHB    9 12 9 3 0 3 6 17 0 0 ;PUSH N Bytes
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
CALL            0 0 17     ;CALL function
MIRP[min,black] estemtc 3  ;Move Indirect Relative Point
CALL            0 3 9      ;CALL function
SHP[rp1]        12         ;SHift Point using reference point
                           #--- PUSHB_4   10 31 9 9 ;PUSH Bytes
                           #--- PUSHW_1   -18       ;PUSH Words
                           #--- NPUSHB    11 9 10 19 10 31 9 13 13 31 12 12 ;PUSH N Bytes
                           #--- PUSHW_1   -6        ;PUSH Words
                           #--- PUSHB_4   12 31 13 20 ;PUSH Bytes
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
MDAP[rnd]       20         ;Move Direct Absolute Point
MDRP[rp0,min,white] 13         ;Move Direct Relative Point
MIRP[rp0,min,white] estemwc 12 ;Move Indirect Relative Point
SHPIX           -6 12      ;SHift point by a PIXel amount
MDAP[rnd]       12         ;Move Direct Absolute Point
MIRP[min,black] estemwc 13 ;Move Indirect Relative Point
SRP0            13         ;Set Reference Point 0
MDRP[rp0,min,white] 9          ;Move Direct Relative Point
MIRP[min,white] estemwc 10 ;Move Indirect Relative Point
SRP1            19         ;Set Reference Point 1
SRP2            10         ;Set Reference Point 2
IP              9          ;Interpolate Point
SHPIX           -18 9      ;SHift point by a PIXel amount
MDAP[rnd]       9          ;Move Direct Absolute Point
MIRP[min,black] estemwc 10 ;Move Indirect Relative Point
                           #--- PUSHB_3   11 9 3    ;PUSH Bytes
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
SRP1            3          ;Set Reference Point 1
SRP2            9          ;Set Reference Point 2
IP              11         ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'yen': """
                           #--- NPUSHB    8 13 4 8 15 3 1 1 0 ;PUSH N Bytes
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
CALL            0 1 1      ;CALL function
MDAP[rnd]       3          ;Move Direct Absolute Point
SHP[rp1]        15         ;SHift Point using reference point
MIRP[min,black] cvt_8 4    ;Move Indirect Relative Point
SHP[rp2]        13         ;SHift Point using reference point
                           #--- NPUSHB    28 9 0 1 18 1 64 1 3 9 1 0 10 64 0 15 9 0 1 10 12 0 10 0 30 4 5 1 17 ;PUSH N Bytes
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
MDAP[rnd]       17         ;Move Direct Absolute Point
MDRP[rp0,rnd,white] 1          ;Move Direct Relative Point
SHP[rp2]        5          ;SHift Point using reference point
CALL            4 30 0 10 0 ;CALL function
SHP[rp2]        12         ;SHift Point using reference point
CALL            10 1 0     ;CALL function
CALL            9 15 0 64  ;CALL function
CALL            10 0 1     ;CALL function
CALL            9 3 1 64   ;CALL function
CALL            1 18       ;CALL function
SRP1            1          ;Set Reference Point 1
SRP2            0          ;Set Reference Point 2
IP              9          ;Interpolate Point
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'z': """
                           #--- NPUSHB    10 3 9 4 3 0 7 9 0 1 0 ;PUSH N Bytes
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
CALL            0 1 0      ;CALL function
MIRP[min,black] estemt 7   ;Move Indirect Relative Point
CALL            0 3 4      ;CALL function
MIRP[min,black] estemt 3   ;Move Indirect Relative Point
                           #--- NPUSHB    8 9 6 3 0 7 31 0 0 ;PUSH N Bytes
                           #--- PUSHW_1   -18       ;PUSH Words
                           #--- NPUSHB    11 0 7 10 7 31 0 6 6 31 2 2 ;PUSH N Bytes
                           #--- PUSHW_1   -6        ;PUSH Words
                           #--- PUSHB_4   2 31 6 11 ;PUSH Bytes
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
MDAP[rnd]       11         ;Move Direct Absolute Point
MDRP[rp0,min,white] 6          ;Move Direct Relative Point
MIRP[rp0,min,white] estemwc 2  ;Move Indirect Relative Point
SHPIX           -6 2       ;SHift point by a PIXel amount
MDAP[rnd]       2          ;Move Direct Absolute Point
MIRP[min,black] estemwc 6  ;Move Indirect Relative Point
SRP0            6          ;Set Reference Point 0
MDRP[rp0,min,white] 0          ;Move Direct Relative Point
MIRP[min,white] estemwc 7  ;Move Indirect Relative Point
SRP1            10         ;Set Reference Point 1
SRP2            7          ;Set Reference Point 2
IP              0          ;Interpolate Point
SHPIX           -18 0      ;SHift point by a PIXel amount
MDAP[rnd]       0          ;Move Direct Absolute Point
MIRP[min,black] estemwc 7  ;Move Indirect Relative Point
SRP0            0          ;Set Reference Point 0
MDRP[grey]      3          ;Move Direct Relative Point
SRP0            6          ;Set Reference Point 0
MDRP[grey]      9          ;Move Direct Relative Point
                           #--- PUSHB_5   6 3 1 7 0 ;PUSH Bytes
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
SRP1            0          ;Set Reference Point 1
SRP2            7          ;Set Reference Point 2
IP              1          ;Interpolate Point
SRP1            3          ;Set Reference Point 1
IP              6          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

    'zero': """
                           #--- NPUSHB    10 18 6 6 5 0 12 6 0 1 0 ;PUSH N Bytes
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
CALL            0 1 0      ;CALL function
MIRP[min,black] estemtc 12 ;Move Indirect Relative Point
CALL            0 5 6      ;CALL function
MIRP[min,black] estemtc 18 ;Move Indirect Relative Point
                           #--- PUSHB_4   21 10 3 3 ;PUSH Bytes
                           #--- PUSHW_1   -18       ;PUSH Words
                           #--- NPUSHB    11 3 21 24 21 10 3 9 9 10 15 15 ;PUSH N Bytes
                           #--- PUSHW_1   -6        ;PUSH Words
                           #--- PUSHB_4   15 10 9 25 ;PUSH Bytes
SVTCA[x-axis]              ;Set freedom and projection Vectors To Coordinate Axis
MDAP[rnd]       25         ;Move Direct Absolute Point
MDRP[rp0,min,white] 9          ;Move Direct Relative Point
MIRP[rp0,min,white] estemw 15  ;Move Indirect Relative Point
SHPIX           -6 15      ;SHift point by a PIXel amount
MDAP[rnd]       15         ;Move Direct Absolute Point
MIRP[min,black] estemw 9   ;Move Indirect Relative Point
SRP0            9          ;Set Reference Point 0
MDRP[rp0,min,white] 3          ;Move Direct Relative Point
MIRP[min,white] estemw 21  ;Move Indirect Relative Point
SRP1            24         ;Set Reference Point 1
SRP2            21         ;Set Reference Point 2
IP              3          ;Interpolate Point
SHPIX           -18 3      ;SHift point by a PIXel amount
MDAP[rnd]       3          ;Move Direct Absolute Point
MIRP[min,black] estemw 21  ;Move Indirect Relative Point
                           #--- PUSHB_4   9 3 18 12 ;PUSH Bytes
SVTCA[y-axis]              ;Set freedom and projection Vectors To Coordinate Axis
SRP1            12         ;Set Reference Point 1
SRP2            18         ;Set Reference Point 2
IP              3          ;Interpolate Point
IP              9          ;Interpolate Point
IUP[y]                     ;Interpolate Untouched Points through the outline
IUP[x]                     ;Interpolate Untouched Points through the outline
""",

}

### THESE LINES IN THE BOTTOM
from dttcmd import *
self_func = []
for i in dir():
    if callable(eval(i)): self_func.append(i)

for i in pseudo_code_dict.keys():
    p_list = pseudo_code_dict[i].split('\n')
    for j in range(len(p_list)):
        if '(' in p_list[j]:
            if p_list[j].split('(',1)[0] in self_func:
                l = [n for n in range(len(p_list[j])) if p_list[j][n] == ')']
                t = p_list[j][:l[-1]+1]
                p_list[j] = p_list[j].replace(t, eval(t))
    pseudo_code_dict[i] = '\n'.join(p_list)

