#!/usr/bin/env python
#   #----- MODIFY pseudo_code_dict BY -----------
#   #----- SUBSTITUTE FUNCTION IN TEXT FORM -----
#   #----- TO REAL pseudo_code ------------------
#   

from dttcmd import *

func_arg_list = [
[2, 0], [1, 0], [3, 1], [1, 1], [4, 0],
[0, 1], [0, 1], [0, 1], [3, 0], [2, 0],
[2, 0], [1, 0], [1, 0], [4, 0], [3, 0],
[4, 0], [2, 0], [2, 0], [2, 0], [3, 0],
[0, 0], [2, 2], [4, 0], [3, 0], [0, 0],
]

cvt_dict = {
    'evheight_lu' : 0,   #-422
        'tvheight_lu' : 0,   #-422
        'evheight_p' : 0,   #-422
    'vbase'         : 1,   #0
    'tvheight_num'  : 2,   #908
    'evheight'      : 3,   #1062
    'tvheight' : 4,   #1140
    'ecvheight' : 5,   #1450
        'tvheight_po' : 5,   #1450
        'evheight_b'  : 5,   #1450
    'estemtc' : 6,   #218
        'ecstemt' : 6,   #218
        'tstemtc' : 6,   #218
    'cvt_7' : 7,   #130
    'cvt_8' : 8,   #139
    'estemt' : 9,   #207
        'tstemt' : 9,   #207
        'ecstemt_thin': 9,   #207
    'estemw' : 10,   #240
    'tstemw' : 11,   #240
    'ecstemw' : 12,   #253
    'cvt_13' : 13,   #233
    'cvt_14' : 14,   #242
    'cvt_15' : 15,   #214
    'cvt_16' : 16,   #188
        'tstemw_sara' : 16,   #188
        'stemwa' : 16,   #188
    'cvt_17' : 17,   #216
    'cvt_18' : 18,   #210
    'estem_174' : 19,   #174
    'cvt_20' : 20,   #177
        'tstemt_sara':20,
    'estem_230' : 21,   #230
    'cvt_22' : 22,   #113
        'head_sara_stem' : 22,   #113
    'cvt_23' : 23,   #133
#USER LAND
    'tvheight_num_shoot' : 24,  #908+24=932
    'evheight_shoot' : 25,      #1062+24=1086
    'tvheight_shoot' : 26,      #1140+24=1164
    'ecvheight_shoot' : 27,     #1450+27=1477
    'headstem'  : 28,    #140
    'headdia'   : 29,    #430
    'hsph' : 30,    #290 
    'estemwc'   : 31,   #260
    'ecstemwc'   : 32,   #273
    'evbase_shoot': 33,  #24
        'tvbase_shoot': 33,  #24
    'head_sara':    34, #360
    'tstemt_thin':  35, #172
    'tstemtc_thin': 36, #217
    'estemtc_thin': 37, #191
    'ecstemtc':     38, #228
    'estem_276':    39, #276
    }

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
#---GENERATE STEM FUNCTION---
#predefine delta string of stem (put before gen_cvt_func)
ds_head_sara_stem = "9-4 10-4 "

#SPECIAL
#ds_slant = "11-1 12-2 13-3 14-3 15-4 16-4 "
ds_slant = ""

#AUTO THIN DELTA STRING, USE IN AUTO GENERATE stemt FUNCTION
ds_autothin = "14-1 15-1 16-1 "
#
gen_cvt_func_dict = {
    #MIRP[min,black]
#    'mirp-mb':   ['ecstem*','estem*','tstem*','stem*','headdia'],
    'mirp-mb':   ['ecstemw*','estemw*','tstemw*','stem_*','headdia','estem_*'],
    #MIRP[min,rnd,grey]
    #'mirp-mrg':  ['headdia','headstem*','head_sara_stem','head_sara'],
    #MIRP[white]
    'mirp-w':  ['headhole'],
    #MIRP[grey]
    'mirp-g':  ['hsph'],
    #MIRP[black]
#    'mirp-b' : ['headstem*','head_sara_stem','head_sara'],
    'mirp-b' : ['headstem*','head_sara_stem','head_sara','ecstemt*','estemt*','tstemt*'],
    #MIAP[rnd]
    'miap-r' : ['evheight*','tvheight*','ecvheight*','evbase*'],
    }

#create function from cvt value
#ex: estemw
#   -> estemw_1  = mirpmb('estemw',ds_estemw,direction='+')
#   -> estemw0_1 = mirp0mb('estemw',ds_estemw,direction='+')
#   -> estemw_2  = mirpmb('estemw',ds_estemw,direction='-')
#   -> estemw0_2 = mirp0mb('estemw',ds_estemw,direction='-')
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
        for j in ['_1','0_1','_2','0_2']:
           #1=forward/bottomup, #2=reverse/topdown
            add1 = ''
            if arg[:4] == 'call':
                cmd_line = '"%s %s ' % (arg.upper(),i,) + '%s" ' + '% (s,)'
                if j[0] == '0':
                    add1 = 'srp0(s)'
            else:
                c,a = arg.split('-')
                if c in ['miap','mdap']:
                    if j[0] == '0':
                        cmd = c + a
                    else:
                        #MIAP and MDAP the point must be rp0 only
                        continue
                else:
                    if j[0] == '0':    #m=move rp0
                        cmd = c + '0' + a
                    else:
                        cmd = c + a
                cmd_line = '%s("%s",s)' % (cmd,i,)  #mirp('cvt',s)

            if j[-1] == '1': #1=forward/bottomup, #2=reverse/topdown
                direction = '+'
            else:
                direction = '-'

            #AUTO GENERATE delta string
            try:    #if ds_CVT is defined
                exec "ds = ds_%s " % (i,)
            except: #else
                exec "ds_%s = ''" % (i,)

            #GEN FUNCTION
            exec '''def %s%s(s,direction="%s"):
    return pl(""
        , %s
        , f_dstr(s,ds_%s,direction)
        , %s
        )
''' % (i,j,direction,cmd_line,i,add1,)

            #GEN EXTRA FUNC FOR THIN OF estemt, tstemt
            #USE IN UPPER STEM OF kho_khai, kho_kwai
            #***PREDEFINE: ds_estemt_autothin
            #if arg[:4] == 'mirp' and i in ['ecstemt','ecstemtc','estemt','estemtc','tstemt','tstemtc']:
            if i in ['ecstemt','ecstemtc','estemt','estemtc','tstemt','tstemtc']:
                #AUTO GENERATE delta string
                try:
                    exec "ds_%s_autothin = sum_dstr(ds_%s + ds_autothin" % (i,i,)
                except:
                    exec "ds_%s_autothin = ds_autothin" % (i,)
                #GEN FUNC
                exec '''def %s_autothin%s(s,direction="%s"):
    return pl(""
        , %s
        , f_dstr(s,ds_%s_autothin,direction)
        )
''' % (i,j,direction,cmd_line,i,)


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


pseudo_prep = pl("""
    f_push      511        ;#--- PUSHW_1    511        ;: PUSH Words
SCANCTRL        &_511      ;511: SCAN conversion ConTRoL
    f_push      1          ;#--- PUSHB_1    1          ;: PUSH Bytes
SCANTYPE        &_1        ;1: SCANTYPE
SVTCA[y-axis]              ;: Set freedom and projection Vectors To Coordinate Axis
MPPEM                      ;: Measure Pixels Per EM
    f_push      8          ;#--- PUSHB_1    8          ;&_MPPEM_1: PUSH Bytes
LT              &_8 &_MPPEM_1 ;8 &_MPPEM_1: Less Than
IF              &_LT_1     ;&_LT_1: IF test
    f_push      1 1        ;#--- PUSHB_2    1 1        ;: PUSH Bytes
INSTCTRL        &_1 &_1    ;1 1: INSTRuction execution ConTRoL
EIF                        ;  : End IF
#    f_push      6 70       ;#--- PUSHB_2    70 6       ;: PUSH Bytes
#CALL            &_6        ;6 70: CALL function
#IF              &_f6_retval_1 ;&_f6_retval_1 70: IF test
#POP             &_70       ;70: POP top stack element
#    f_push      16         ;#--- PUSHB_1    16         ;: PUSH Bytes
#EIF                        ;16: End IF
#MPPEM                      ;16: Measure Pixels Per EM
#    f_push      20         ;#--- PUSHB_1    20         ;&_MPPEM_1 16: PUSH Bytes
#GT              &_20 &_MPPEM_1 ;20 &_MPPEM_1 16: Greater Than
#IF              &_GT_1     ;&_GT_1 16: IF test
#POP             &_16       ;16: POP top stack element
#    f_push      128        ;#--- PUSHB_1    128        ;: PUSH Bytes
#EIF                        ;128: End IF
#SCVTCI          &_128      ;128: Set Control Value Table Cut-In
    f_push      6          ;#--- PUSHB_1    6          ;: PUSH Bytes
#CALL            &_6        ;6: CALL function
#NOT             &_f6_retval_1 ;&_f6_retval_1: logical NOT
#IF              &_NOT_1    ;&_NOT_1: IF test
#SVTCA[y-axis]              ;: Set freedom and projection Vectors To Coordinate Axis
#    f_push      6          ;#--- PUSHB_1    6          ;: PUSH Bytes
#DUP             &_6        ;6: DUPlicate top stack element
#RCVT            &_DUP_1    ;&_DUP_1 &_DUP_2: Read Control Value Table entry
#    f_push      3          ;#--- PUSHB_1    3          ;&_RCVT_1 &_DUP_2: PUSH Bytes
#CALL            &_3 &_RCVT_1 ;3 &_RCVT_1 &_DUP_2: CALL function
#WCVTP           &_f3_retval_1 &_DUP_2 ;&_f3_retval_1 &_DUP_2: Write Control Value Table in Pixel units
#    f_push      9          ;#--- PUSHB_1    9          ;: PUSH Bytes
#DUP             &_9        ;9: DUPlicate top stack element
#RCVT            &_DUP_1    ;&_DUP_1 &_DUP_2: Read Control Value Table entry
#    f_push      2 99 6     ;#--- PUSHB_3    6 99 2     ;&_RCVT_1 &_DUP_2: PUSH Bytes
#CALL            &_2 &_99 &_6 &_RCVT_1 ;2 99 6: CALL function
#    f_push      3          ;#--- PUSHB_1    3          ;&_f2_retval_1 &_DUP_2: PUSH Bytes
#CALL            &_3 &_f2_retval_1 ;3 &_f2_retval_1 &_DUP_2: CALL function
#WCVTP           &_f3_retval_1 &_DUP_2 ;&_f3_retval_1 &_DUP_2: Write Control Value Table in Pixel units
#    f_push      8          ;#--- PUSHB_1    8          ;: PUSH Bytes
#DUP             &_8        ;8: DUPlicate top stack element
#RCVT            &_DUP_1    ;&_DUP_1 &_DUP_2: Read Control Value Table entry
#    f_push      2 24 9     ;#--- PUSHB_3    9 24 2     ;&_RCVT_1 &_DUP_2: PUSH Bytes
#CALL            &_2 &_24 &_9 &_RCVT_1 ;2 24 9: CALL function
#    f_push      3          ;#--- PUSHB_1    3          ;&_f2_retval_1 &_DUP_2: PUSH Bytes
#CALL            &_3 &_f2_retval_1 ;3 &_f2_retval_1 &_DUP_2: CALL function
#WCVTP           &_f3_retval_1 &_DUP_2 ;&_f3_retval_1 &_DUP_2: Write Control Value Table in Pixel units
#    f_push      7          ;#--- PUSHB_1    7          ;: PUSH Bytes
#DUP             &_7        ;7: DUPlicate top stack element
#RCVT            &_DUP_1    ;&_DUP_1 &_DUP_2: Read Control Value Table entry
#    f_push      2 15 8     ;#--- PUSHB_3    8 15 2     ;&_RCVT_1 &_DUP_2: PUSH Bytes
#CALL            &_2 &_15 &_8 &_RCVT_1 ;2 15 8: CALL function
#    f_push      3          ;#--- PUSHB_1    3          ;&_f2_retval_1 &_DUP_2: PUSH Bytes
#CALL            &_3 &_f2_retval_1 ;3 &_f2_retval_1 &_DUP_2: CALL function
#WCVTP           &_f3_retval_1 &_DUP_2 ;&_f3_retval_1 &_DUP_2: Write Control Value Table in Pixel units
#SVTCA[x-axis]              ;: Set freedom and projection Vectors To Coordinate Axis
#    f_push      10         ;#--- PUSHB_1    10         ;: PUSH Bytes
#DUP             &_10       ;10: DUPlicate top stack element
#RCVT            &_DUP_1    ;&_DUP_1 &_DUP_2: Read Control Value Table entry
#    f_push      3          ;#--- PUSHB_1    3          ;&_RCVT_1 &_DUP_2: PUSH Bytes
#CALL            &_3 &_RCVT_1 ;3 &_RCVT_1 &_DUP_2: CALL function
#WCVTP           &_f3_retval_1 &_DUP_2 ;&_f3_retval_1 &_DUP_2: Write Control Value Table in Pixel units
#    f_push      11         ;#--- PUSHB_1    11         ;: PUSH Bytes
#DUP             &_11       ;11: DUPlicate top stack element
#RCVT            &_DUP_1    ;&_DUP_1 &_DUP_2: Read Control Value Table entry
#    f_push      2 32767 10 ;#--- PUSHW_3    10 32767 2  ;&_RCVT_1 &_DUP_2: PUSH Words
#CALL            &_2 &_32767 &_10 &_RCVT_1 ;2 32767 10: CALL function
#    f_push      70 3       ;#--- PUSHB_2    3 70       ;&_f2_retval_1 &_DUP_2: PUSH Bytes
#SROUND          &_70       ;70 3 &_f2_retval_1: Super ROUND
#CALL            &_3 &_f2_retval_1 ;3 &_f2_retval_1 &_DUP_2: CALL function
#WCVTP           &_f3_retval_1 &_DUP_2 ;&_f3_retval_1 &_DUP_2: Write Control Value Table in Pixel units
#    f_push      12         ;#--- PUSHB_1    12         ;: PUSH Bytes
#DUP             &_12       ;12: DUPlicate top stack element
#RCVT            &_DUP_1    ;&_DUP_1 &_DUP_2: Read Control Value Table entry
#    f_push      2 89 11    ;#--- PUSHB_3    11 89 2    ;&_RCVT_1 &_DUP_2: PUSH Bytes
#CALL            &_2 &_89 &_11 &_RCVT_1 ;2 89 11: CALL function
#    f_push      70 3       ;#--- PUSHB_2    3 70       ;&_f2_retval_1 &_DUP_2: PUSH Bytes
#SROUND          &_70       ;70 3 &_f2_retval_1: Super ROUND
#CALL            &_3 &_f2_retval_1 ;3 &_f2_retval_1 &_DUP_2: CALL function
#WCVTP           &_f3_retval_1 &_DUP_2 ;&_f3_retval_1 &_DUP_2: Write Control Value Table in Pixel units
#EIF                        ;  : End IF
#    f_push      20         ;#--- PUSHB_1    20         ;: PUSH Bytes
#CALL            &_20       ;20: CALL function
#F#
"""
, sx()
#, fc_dstr('estemw',"9+2 10+6 11+5 12+4 13+3 14+2 15+1 ")
, fc_dstr('headstem',"9+3 10+2 11+2 12+1 13+1 15-1 16-2 17-3 18-4 19-3 20-3 21-4 22-4 23-5 24-2 25-3 26-3 27-3 28-2 29-2 30-3 31-3 32-4 ")
, fc_dstr('hsph', "9-2 10-3 11-4 12-5 13-6 14+1 16-1 17-2 18-2 19+2 20+2 ")
, "#F#"
, sy()
#, fc_dstr('estemt', "12-1 13-1 14-1 ")
, fc_dstr('estemtc', "12-1 13-1 14-1 ")
, fc_dstr('evheight', "16+8 18+8 20+8 22+8 24+8 26+8 33+8 35+8 37+8 39+8 41+8 ")       #
, fc_dstr('evheight_shoot', "16+8 ")
, fc_dstr('ecvheight', "16+8 19+8 23+8 26+8 30+8 33+8 34+8 36+8 37+8 40+8 41+8 ")       #
#, fc_dstr('ecvheight_shoot', "27-8 ")
    )

pseudo_fpgm = """
    f_push      0          ;#--- PUSHB_1    0          ;: PUSH Bytes
FDEF &_0        ;0: Function DEFinition
    f_push      0          ;#--- PUSHB_1    0          ;: PUSH Bytes
SZP0            &_0        ;0: Set Zone Pointer 0
MPPEM                      ;: Measure Pixels Per EM
    f_push      42         ;#--- PUSHB_1    42         ;&_MPPEM_1: PUSH Bytes
LT              &_42 &_MPPEM_1 ;42 &_MPPEM_1: Less Than
IF              &_LT_1     ;&_LT_1: IF test
    f_push      74         ;#--- PUSHB_1    74         ;: PUSH Bytes
SROUND          &_74       ;74: Super ROUND
EIF                        ;  : End IF
    f_push      0          ;#--- PUSHB_1    0          ;: PUSH Bytes
SWAP            &_0 &_arg_1 ;0: SWAP the top two elements on the stack
MIAP[rnd]       &_SWAP_1 &_SWAP_2 ;&_SWAP_1 &_SWAP_2: Move Indirect Absolute Point
RTG                        ;: Round To Grid
    f_push      6          ;#--- PUSHB_1    6          ;: PUSH Bytes
CALL            &_6        ;6: CALL function
IF              &_f6_retval_1 ;&_f6_retval_1: IF test
RTDG                       ;: Round To Double Grid
EIF                        ;  : End IF
MPPEM                      ;: Measure Pixels Per EM
    f_push      42         ;#--- PUSHB_1    42         ;&_MPPEM_1: PUSH Bytes
LT              &_42 &_MPPEM_1 ;42 &_MPPEM_1: Less Than
IF              &_LT_1     ;&_LT_1: IF test
RDTG                       ;: Round Down To Grid
EIF                        ;  : End IF
DUP             &_arg_2    ;: DUPlicate top stack element
MDRP[rp0,rnd,grey] &_DUP_1    ;&_DUP_1 &_DUP_2: Move Direct Relative Point
    f_push      1          ;#--- PUSHB_1    1          ;&_DUP_2: PUSH Bytes
SZP0            &_1        ;1 &_DUP_2: Set Zone Pointer 0
MDAP[no-rnd]    &_DUP_2    ;&_DUP_2: Move Direct Absolute Point
RTG                        ;: Round To Grid
ENDF                       ;: END Function definition
#ARG_COUNT=2:
#RET_COUNT=0: 
#------------------
    f_push      1          ;#--- PUSHB_1    1          ;: PUSH Bytes
FDEF &_1        ;1: Function DEFinition
DUP             &_arg_1    ;: DUPlicate top stack element
MDRP[rp0,min,white] &_DUP_1    ;&_DUP_1 &_DUP_2: Move Direct Relative Point
    f_push      12         ;#--- PUSHB_1    12         ;&_DUP_2: PUSH Bytes
CALL            &_12 &_DUP_2 ;12 &_DUP_2: CALL function
ENDF                       ;: END Function definition
#ARG_COUNT=1:
#RET_COUNT=0: 
#------------------
    f_push      2          ;#--- PUSHB_1    2          ;: PUSH Bytes
FDEF &_2        ;2: Function DEFinition
MPPEM                      ;: Measure Pixels Per EM
GT              &_MPPEM_1 &_arg_1 ;&_MPPEM_1: Greater Than
IF              &_GT_1     ;&_GT_1: IF test
RCVT            &_arg_2    ;: Read Control Value Table entry
SWAP            &_RCVT_1 &_arg_3 ;&_RCVT_1: SWAP the top two elements on the stack
EIF                        ;&_SWAP_1 &_SWAP_2: End IF
POP             &_SWAP_1   ;&_SWAP_1 &_SWAP_2: POP top stack element
ENDF                       ;&_SWAP_2: END Function definition
#ARG_COUNT=3:
#RET_COUNT=1: &_SWAP_2
#RET_STACK: &_SWAP_2
#------------------
    f_push      3          ;#--- PUSHB_1    3          ;: PUSH Bytes
FDEF &_3        ;3: Function DEFinition
ROUND[Black]    &_arg_1    ;: ROUND value
RTG                        ;&_ROUND_1: Round To Grid
DUP             &_ROUND_1  ;&_ROUND_1: DUPlicate top stack element
    f_push      64         ;#--- PUSHB_1    64         ;&_DUP_1 &_DUP_2: PUSH Bytes
LT              &_64 &_DUP_1 ;64 &_DUP_1 &_DUP_2: Less Than
IF              &_LT_1     ;&_LT_1 &_DUP_2: IF test
POP             &_DUP_2    ;&_DUP_2: POP top stack element
    f_push      64         ;#--- PUSHB_1    64         ;: PUSH Bytes
EIF                        ;64: End IF
ENDF                       ;64: END Function definition
#ARG_COUNT=1:
#RET_COUNT=1: 64
#RET_STACK: 64
#------------------
    f_push      4          ;#--- PUSHB_1    4          ;: PUSH Bytes
FDEF &_4        ;4: Function DEFinition
    f_push      6          ;#--- PUSHB_1    6          ;: PUSH Bytes
CALL            &_6        ;6: CALL function
IF              &_f6_retval_1 ;&_f6_retval_1: IF test
POP             &_arg_1    ;: POP top stack element
SWAP            &_arg_2 &_arg_3 ;: SWAP the top two elements on the stack
POP             &_SWAP_1   ;&_SWAP_1 &_SWAP_2: POP top stack element
ROFF                       ;&_SWAP_2: Round OFF
IF              &_SWAP_2   ;&_SWAP_2: IF test
MDRP[rp0,min,rnd,black] &_arg_4    ;: Move Direct Relative Point
ELSE                       ;: ELSE clause
MDRP[min,rnd,black] &_arg_4    ;: Move Direct Relative Point
EIF                        ;  : End IF
ELSE                       ;: ELSE clause
MPPEM                      ;: Measure Pixels Per EM
GT              &_MPPEM_1 &_arg_1 ;&_MPPEM_1: Greater Than
IF              &_GT_1     ;&_GT_1: IF test
IF              &_arg_2    ; : IF test
MIRP[rp0,min,rnd,black] &_arg_3 &_arg_4 ;: Move Indirect Relative Point
ELSE                       ;: ELSE clause
MIRP[min,rnd,black] &_arg_3 &_arg_4 ;: Move Indirect Relative Point
EIF                        ;  : End IF
ELSE                       ;: ELSE clause
SWAP            &_arg_2 &_arg_3 ;: SWAP the top two elements on the stack
POP             &_SWAP_1   ;&_SWAP_1 &_SWAP_2: POP top stack element
    f_push      5          ;#--- PUSHB_1    5          ;&_SWAP_2: PUSH Bytes
CALL            &_5        ;5 &_SWAP_2: CALL function
IF              &_f5_retval_1 ;&_f5_retval_1 &_SWAP_2: IF test
    f_push      70         ;#--- PUSHB_1    70         ;&_SWAP_2: PUSH Bytes
SROUND          &_70       ;70 &_SWAP_2: Super ROUND
EIF                        ;&_SWAP_2: End IF
IF              &_SWAP_2   ;&_SWAP_2: IF test
MDRP[rp0,min,rnd,black] &_arg_4    ;: Move Direct Relative Point
ELSE                       ;: ELSE clause
MDRP[min,rnd,black] &_arg_4    ;: Move Direct Relative Point
EIF                        ;  : End IF
EIF                        ;  : End IF
EIF                        ;  : End IF
RTG                        ;: Round To Grid
ENDF                       ;: END Function definition
#ARG_COUNT=4:
#RET_COUNT=0: 
#------------------
    f_push      5          ;#--- PUSHB_1    5          ;: PUSH Bytes
FDEF &_5        ;5: Function DEFinition
GFV                        ;: Get Freedom Vector
NOT             &_GFV_1    ;&_GFV_1 &_GFV_2: logical NOT
AND             &_NOT_1 &_GFV_2 ;&_NOT_1 &_GFV_2: logical AND
ENDF                       ;&_AND_1: END Function definition
#ARG_COUNT=0:
#RET_COUNT=1: &_AND_1
#RET_STACK: &_AND_1
#------------------
    f_push      6          ;#--- PUSHB_1    6          ;: PUSH Bytes
FDEF &_6        ;6: Function DEFinition
    f_push      1 34       ;#--- PUSHB_2    34 1       ;: PUSH Bytes
GETINFO         &_1        ;1 34: GET INFOrmation
LT              &_GETINFO_1 &_34 ;&_GETINFO_1 34: Less Than
IF              &_LT_1     ;&_LT_1: IF test
    f_push      32         ;#--- PUSHB_1    32         ;: PUSH Bytes
GETINFO         &_32       ;32: GET INFOrmation
NOT             &_GETINFO_1 ;&_GETINFO_1: logical NOT
NOT             &_NOT_1    ;&_NOT_1: logical NOT
ELSE                       ;&_NOT_1: ELSE clause
    f_push      0          ;#--- PUSHB_1    0          ;&_NOT_1: PUSH Bytes
EIF                        ;0 &_NOT_1: End IF
ENDF                       ;&_NOT_1: END Function definition
#ARG_COUNT=0:
#RET_COUNT=1: &_NOT_1
#RET_STACK: &_NOT_1
#------------------
    f_push      7          ;#--- PUSHB_1    7          ;: PUSH Bytes
FDEF &_7        ;7: Function DEFinition
    f_push      1 36       ;#--- PUSHB_2    36 1       ;: PUSH Bytes
GETINFO         &_1        ;1 36: GET INFOrmation
LT              &_GETINFO_1 &_36 ;&_GETINFO_1 36: Less Than
IF              &_LT_1     ;&_LT_1: IF test
    f_push      64         ;#--- PUSHB_1    64         ;: PUSH Bytes
GETINFO         &_64       ;64: GET INFOrmation
NOT             &_GETINFO_1 ;&_GETINFO_1: logical NOT
NOT             &_NOT_1    ;&_NOT_1: logical NOT
ELSE                       ;&_NOT_1: ELSE clause
    f_push      0          ;#--- PUSHB_1    0          ;&_NOT_1: PUSH Bytes
EIF                        ;0 &_NOT_1: End IF
ENDF                       ;&_NOT_1: END Function definition
#ARG_COUNT=0:
#RET_COUNT=1: &_NOT_1
#RET_STACK: &_NOT_1
#------------------
    f_push      8          ;#--- PUSHB_1    8          ;: PUSH Bytes
FDEF &_8        ;8: Function DEFinition
SRP2            &_arg_1    ;: Set Reference Point 2
SRP1            &_arg_2    ;: Set Reference Point 1
DUP             &_arg_3    ;: DUPlicate top stack element
IP              &_DUP_1    ;&_DUP_1 &_DUP_2: Interpolate Point
MDAP[rnd]       &_DUP_2    ;&_DUP_2: Move Direct Absolute Point
ENDF                       ;: END Function definition
#ARG_COUNT=3:
#RET_COUNT=0: 
#------------------
    f_push      9          ;#--- PUSHB_1    9          ;: PUSH Bytes
FDEF &_9        ;9: Function DEFinition
DUP             &_arg_1    ;: DUPlicate top stack element
RDTG                       ;&_DUP_1 &_DUP_2: Round Down To Grid
    f_push      6          ;#--- PUSHB_1    6          ;&_DUP_1 &_DUP_2: PUSH Bytes
CALL            &_6        ;6 &_DUP_1 &_DUP_2: CALL function
IF              &_f6_retval_1 ;&_f6_retval_1 &_DUP_1 &_DUP_2: IF test
MDRP[rnd,grey]  &_DUP_1    ;&_DUP_1 &_DUP_2: Move Direct Relative Point
ELSE                       ;&_DUP_2: ELSE clause
MDRP[min,rnd,black] &_DUP_2    ;&_DUP_2: Move Direct Relative Point
EIF                        ;  : End IF
DUP             &_DUP_2    ;&_DUP_2: DUPlicate top stack element
    f_push      3          ;#--- PUSHB_1    3          ;&_DUP_1 &_DUP_2: PUSH Bytes
CINDEX          &_3        ;3 &_DUP_1 &_DUP_2: Copy the INDEXed element to the top of the stack
MD[grid]        &_CINDEX_1 &_DUP_1 ;&_CINDEX_1 &_DUP_1 &_DUP_2: Measure Distance
SWAP            &_MD_1 &_DUP_2 ;&_MD_1 &_DUP_2: SWAP the top two elements on the stack
DUP             &_SWAP_1   ;&_SWAP_1 &_SWAP_2: DUPlicate top stack element
    f_push      4          ;#--- PUSHB_1    4          ;&_DUP_1 &_DUP_2 &_SWAP_2: PUSH Bytes
MINDEX          &_4        ;4 &_DUP_1 &_DUP_2: Move the INDEXed element to the top of the stack
MD[orig]        &_MINDEX_1 &_DUP_1 ;&_MINDEX_1 &_DUP_1 &_DUP_2: Measure Distance
    f_push      0          ;#--- PUSHB_1    0          ;&_MD_1 &_DUP_2 &_SWAP_2: PUSH Bytes
LT              &_0 &_MD_1 ;0 &_MD_1 &_DUP_2: Less Than
IF              &_LT_1     ;&_LT_1 &_DUP_2 &_SWAP_2: IF test
ROLL            &_DUP_2 &_SWAP_2 &_arg_2 ;&_DUP_2 &_SWAP_2: ROLL the top three stack elements
NEG             &_ROLL_1   ;&_ROLL_1 &_ROLL_2 &_ROLL_3: NEGate
ROLL            &_NEG_1 &_ROLL_2 &_ROLL_3 ;&_NEG_1 &_ROLL_2 &_ROLL_3: ROLL the top three stack elements
SUB             &_ROLL_1 &_ROLL_2 ;&_ROLL_1 &_ROLL_2 &_ROLL_3: SUBtract
DUP             &_SUB_1    ;&_SUB_1 &_ROLL_3: DUPlicate top stack element
    f_push      0          ;#--- PUSHB_1    0          ;&_DUP_1 &_DUP_2 &_ROLL_3: PUSH Bytes
LT              &_0 &_DUP_1 ;0 &_DUP_1 &_DUP_2: Less Than
IF              &_LT_1     ;&_LT_1 &_DUP_2 &_ROLL_3: IF test
SHPIX           &_DUP_2 &_ROLL_3 ;&_DUP_2 &_ROLL_3: SHift point by a PIXel amount
ELSE                       ;: ELSE clause
POP             &_arg_3    ;: POP top stack element
POP             &_arg_4    ;: POP top stack element
EIF                        ;  : End IF
ELSE                       ;: ELSE clause
ROLL            &_arg_2 &_arg_3 &_arg_4 ;: ROLL the top three stack elements
ROLL            &_ROLL_1 &_ROLL_2 &_ROLL_3 ;&_ROLL_1 &_ROLL_2 &_ROLL_3: ROLL the top three stack elements
SUB             &_ROLL_1 &_ROLL_2 ;&_ROLL_1 &_ROLL_2 &_ROLL_3: SUBtract
DUP             &_SUB_1    ;&_SUB_1 &_ROLL_3: DUPlicate top stack element
    f_push      0          ;#--- PUSHB_1    0          ;&_DUP_1 &_DUP_2 &_ROLL_3: PUSH Bytes
GT              &_0 &_DUP_1 ;0 &_DUP_1 &_DUP_2: Greater Than
IF              &_GT_1     ;&_GT_1 &_DUP_2 &_ROLL_3: IF test
SHPIX           &_DUP_2 &_ROLL_3 ;&_DUP_2 &_ROLL_3: SHift point by a PIXel amount
ELSE                       ;: ELSE clause
POP             &_arg_5    ;: POP top stack element
POP             &_arg_6    ;: POP top stack element
EIF                        ;  : End IF
EIF                        ;  : End IF
RTG                        ;: Round To Grid
ENDF                       ;: END Function definition
#ARG_COUNT=2:
#RET_COUNT=0: 
#------------------
    f_push      10         ;#--- PUSHB_1    10         ;: PUSH Bytes
FDEF &_10       ;10: Function DEFinition
    f_push      6          ;#--- PUSHB_1    6          ;: PUSH Bytes
CALL            &_6        ;6: CALL function
IF              &_f6_retval_1 ;&_f6_retval_1: IF test
POP             &_arg_1    ;: POP top stack element
SRP0            &_arg_2    ;: Set Reference Point 0
ELSE                       ;: ELSE clause
SRP0            &_arg_1    ;: Set Reference Point 0
POP             &_arg_2    ;: POP top stack element
EIF                        ;  : End IF
ENDF                       ;: END Function definition
#ARG_COUNT=2:
#RET_COUNT=0: 
#------------------
    f_push      11         ;#--- PUSHB_1    11         ;: PUSH Bytes
FDEF &_11       ;11: Function DEFinition
DUP             &_arg_1    ;: DUPlicate top stack element
MDRP[rp0,white] &_DUP_1    ;&_DUP_1 &_DUP_2: Move Direct Relative Point
    f_push      12         ;#--- PUSHB_1    12         ;&_DUP_2: PUSH Bytes
CALL            &_12 &_DUP_2 ;12 &_DUP_2: CALL function
ENDF                       ;: END Function definition
#ARG_COUNT=1:
#RET_COUNT=0: 
#------------------
    f_push      12         ;#--- PUSHB_1    12         ;: PUSH Bytes
FDEF &_12       ;12: Function DEFinition
DUP             &_arg_1    ;: DUPlicate top stack element
MDAP[rnd]       &_DUP_1    ;&_DUP_1 &_DUP_2: Move Direct Absolute Point
    f_push      7          ;#--- PUSHB_1    7          ;&_DUP_2: PUSH Bytes
CALL            &_7        ;7 &_DUP_2: CALL function
NOT             &_f7_retval_1 ;&_f7_retval_1 &_DUP_2: logical NOT
IF              &_NOT_1    ;&_NOT_1 &_DUP_2: IF test
DUP             &_DUP_2    ;&_DUP_2: DUPlicate top stack element
DUP             &_DUP_1    ;&_DUP_1 &_DUP_2: DUPlicate top stack element
GC[orig]        &_DUP_1    ;&_DUP_1 &_DUP_2 &_DUP_2: Get Coordinate projected onto the projection vector
SWAP            &_GC_1 &_DUP_2 ;&_GC_1 &_DUP_2 &_DUP_2: SWAP the top two elements on the stack
GC[cur]         &_SWAP_1   ;&_SWAP_1 &_SWAP_2 &_DUP_2: Get Coordinate projected onto the projection vector
SUB             &_GC_1 &_SWAP_2 ;&_GC_1 &_SWAP_2 &_DUP_2: SUBtract
ROUND[White]    &_SUB_1    ;&_SUB_1 &_DUP_2: ROUND value
DUP             &_ROUND_1  ;&_ROUND_1 &_DUP_2: DUPlicate top stack element
IF              &_DUP_1    ;&_DUP_1 &_DUP_2 &_DUP_2: IF test
DUP             &_DUP_2    ;&_DUP_2 &_DUP_2: DUPlicate top stack element
ABS             &_DUP_1    ;&_DUP_1 &_DUP_2 &_DUP_2: ABSolute value
DIV             &_ABS_1 &_DUP_2 ;&_ABS_1 &_DUP_2 &_DUP_2: DIVide
SHPIX           &_DIV_1 &_DUP_2 ;&_DIV_1 &_DUP_2: SHift point by a PIXel amount
ELSE                       ;: ELSE clause
POP             &_arg_2    ;: POP top stack element
POP             &_arg_3    ;: POP top stack element
EIF                        ;  : End IF
ELSE                       ;: ELSE clause
POP             &_arg_2    ;: POP top stack element
EIF                        ;  : End IF
ENDF                       ;: END Function definition
#ARG_COUNT=1:
#RET_COUNT=0: 
#------------------
    f_push      13         ;#--- PUSHB_1    13         ;: PUSH Bytes
FDEF &_13       ;13: Function DEFinition
SRP2            &_arg_1    ;: Set Reference Point 2
SRP1            &_arg_2    ;: Set Reference Point 1
DUP             &_arg_3    ;: DUPlicate top stack element
DUP             &_DUP_1    ;&_DUP_1 &_DUP_2: DUPlicate top stack element
IP              &_DUP_1    ;&_DUP_1 &_DUP_2 &_DUP_2: Interpolate Point
MDAP[rnd]       &_DUP_2    ;&_DUP_2 &_DUP_2: Move Direct Absolute Point
DUP             &_DUP_2    ;&_DUP_2: DUPlicate top stack element
ROLL            &_DUP_1 &_DUP_2 &_arg_4 ;&_DUP_1 &_DUP_2: ROLL the top three stack elements
DUP             &_ROLL_1   ;&_ROLL_1 &_ROLL_2 &_ROLL_3: DUPlicate top stack element
GC[orig]        &_DUP_1    ;&_DUP_1 &_DUP_2 &_ROLL_2: Get Coordinate projected onto the projection vector
ROLL            &_GC_1 &_DUP_2 &_ROLL_2 ;&_GC_1 &_DUP_2 &_ROLL_2: ROLL the top three stack elements
GC[cur]         &_ROLL_1   ;&_ROLL_1 &_ROLL_2 &_ROLL_3: Get Coordinate projected onto the projection vector
SUB             &_GC_1 &_ROLL_2 ;&_GC_1 &_ROLL_2 &_ROLL_3: SUBtract
SWAP            &_SUB_1 &_ROLL_3 ;&_SUB_1 &_ROLL_3 &_ROLL_3: SWAP the top two elements on the stack
ROLL            &_SWAP_1 &_SWAP_2 &_ROLL_3 ;&_SWAP_1 &_SWAP_2 &_ROLL_3: ROLL the top three stack elements
DUP             &_ROLL_1   ;&_ROLL_1 &_ROLL_2 &_ROLL_3: DUPlicate top stack element
ROLL            &_DUP_1 &_DUP_2 &_ROLL_2 ;&_DUP_1 &_DUP_2 &_ROLL_2: ROLL the top three stack elements
SWAP            &_ROLL_1 &_ROLL_2 ;&_ROLL_1 &_ROLL_2 &_ROLL_3: SWAP the top two elements on the stack
MD[orig]        &_SWAP_1 &_SWAP_2 ;&_SWAP_1 &_SWAP_2 &_ROLL_3: Measure Distance
    f_push      0          ;#--- PUSHB_1    0          ;&_MD_1 &_ROLL_3 &_ROLL_3: PUSH Bytes
LT              &_0 &_MD_1 ;0 &_MD_1 &_ROLL_3: Less Than
IF              &_LT_1     ;&_LT_1 &_ROLL_3 &_ROLL_3: IF test
SWAP            &_ROLL_3 &_ROLL_3 ;&_ROLL_3 &_ROLL_3: SWAP the top two elements on the stack
    f_push      0          ;#--- PUSHB_1    0          ;&_SWAP_1 &_SWAP_2: PUSH Bytes
GT              &_0 &_SWAP_1 ;0 &_SWAP_1 &_SWAP_2: Greater Than
IF              &_GT_1     ;&_GT_1 &_SWAP_2: IF test
    f_push      64         ;#--- PUSHB_1    64         ;&_SWAP_2: PUSH Bytes
SHPIX           &_64 &_SWAP_2 ;64 &_SWAP_2: SHift point by a PIXel amount
ELSE                       ;: ELSE clause
POP             &_arg_5    ;: POP top stack element
EIF                        ;  : End IF
ELSE                       ;: ELSE clause
SWAP            &_arg_5 &_arg_6 ;: SWAP the top two elements on the stack
    f_push      0          ;#--- PUSHB_1    0          ;&_SWAP_1 &_SWAP_2: PUSH Bytes
LT              &_0 &_SWAP_1 ;0 &_SWAP_1 &_SWAP_2: Less Than
IF              &_LT_1     ;&_LT_1 &_SWAP_2: IF test
    f_push      64         ;#--- PUSHB_1    64         ;&_SWAP_2: PUSH Bytes
NEG             &_64       ;64 &_SWAP_2: NEGate
SHPIX           &_NEG_1 &_SWAP_2 ;&_NEG_1 &_SWAP_2: SHift point by a PIXel amount
ELSE                       ;: ELSE clause
POP             &_arg_7    ;: POP top stack element
EIF                        ;  : End IF
EIF                        ;  : End IF
ENDF                       ;: END Function definition
#ARG_COUNT=4:
#RET_COUNT=0: 
#------------------
    f_push      14         ;#--- PUSHB_1    14         ;: PUSH Bytes
FDEF &_14       ;14: Function DEFinition
    f_push      6          ;#--- PUSHB_1    6          ;: PUSH Bytes
CALL            &_6        ;6: CALL function
IF              &_f6_retval_1 ;&_f6_retval_1: IF test
RTDG                       ;: Round To Double Grid
MDRP[rp0,rnd,white] &_arg_1    ;: Move Direct Relative Point
RTG                        ;: Round To Grid
POP             &_arg_2    ;: POP top stack element
POP             &_arg_3    ;: POP top stack element
ELSE                       ;: ELSE clause
DUP             &_arg_1    ;: DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;&_DUP_1 &_DUP_2: Move Direct Relative Point
ROLL            &_DUP_2 &_arg_2 &_arg_3 ;&_DUP_2: ROLL the top three stack elements
MPPEM                      ;&_ROLL_1 &_ROLL_2 &_ROLL_3: Measure Pixels Per EM
GT              &_MPPEM_1 &_ROLL_1 ;&_MPPEM_1 &_ROLL_1 &_ROLL_2: Greater Than
IF              &_GT_1     ;&_GT_1 &_ROLL_2 &_ROLL_3: IF test
DUP             &_ROLL_2   ;&_ROLL_2 &_ROLL_3: DUPlicate top stack element
ROLL            &_DUP_1 &_DUP_2 &_ROLL_3 ;&_DUP_1 &_DUP_2 &_ROLL_3: ROLL the top three stack elements
SWAP            &_ROLL_1 &_ROLL_2 ;&_ROLL_1 &_ROLL_2 &_ROLL_3: SWAP the top two elements on the stack
MD[grid]        &_SWAP_1 &_SWAP_2 ;&_SWAP_1 &_SWAP_2 &_ROLL_3: Measure Distance
DUP             &_MD_1     ;&_MD_1 &_ROLL_3: DUPlicate top stack element
    f_push      0          ;#--- PUSHB_1    0          ;&_DUP_1 &_DUP_2 &_ROLL_3: PUSH Bytes
NEQ             &_0 &_DUP_1 ;0 &_DUP_1 &_DUP_2: Not EQual
IF              &_NEQ_1    ;&_NEQ_1 &_DUP_2 &_ROLL_3: IF test
SHPIX           &_DUP_2 &_ROLL_3 ;&_DUP_2 &_ROLL_3: SHift point by a PIXel amount
ELSE                       ;: ELSE clause
POP             &_arg_4    ;: POP top stack element
POP             &_arg_5    ;: POP top stack element
EIF                        ;  : End IF
ELSE                       ;: ELSE clause
POP             &_arg_4    ;: POP top stack element
POP             &_arg_5    ;: POP top stack element
EIF                        ;  : End IF
EIF                        ;  : End IF
ENDF                       ;: END Function definition
#ARG_COUNT=3:
#RET_COUNT=0: 
#------------------
    f_push      15         ;#--- PUSHB_1    15         ;: PUSH Bytes
FDEF &_15       ;15: Function DEFinition
SWAP            &_arg_1 &_arg_2 ;: SWAP the top two elements on the stack
DUP             &_SWAP_1   ;&_SWAP_1 &_SWAP_2: DUPlicate top stack element
MDRP[rp0,rnd,white] &_DUP_1    ;&_DUP_1 &_DUP_2 &_SWAP_2: Move Direct Relative Point
DUP             &_DUP_2    ;&_DUP_2 &_SWAP_2: DUPlicate top stack element
MDAP[rnd]       &_DUP_1    ;&_DUP_1 &_DUP_2 &_SWAP_2: Move Direct Absolute Point
    f_push      7          ;#--- PUSHB_1    7          ;&_DUP_2 &_SWAP_2: PUSH Bytes
CALL            &_7        ;7 &_DUP_2 &_SWAP_2: CALL function
NOT             &_f7_retval_1 ;&_f7_retval_1 &_DUP_2 &_SWAP_2: logical NOT
IF              &_NOT_1    ;&_NOT_1 &_DUP_2 &_SWAP_2: IF test
SWAP            &_DUP_2 &_SWAP_2 ;&_DUP_2 &_SWAP_2: SWAP the top two elements on the stack
DUP             &_SWAP_1   ;&_SWAP_1 &_SWAP_2: DUPlicate top stack element
IF              &_DUP_1    ;&_DUP_1 &_DUP_2 &_SWAP_2: IF test
MPPEM                      ;&_DUP_2 &_SWAP_2: Measure Pixels Per EM
GTEQ            &_MPPEM_1 &_DUP_2 ;&_MPPEM_1 &_DUP_2 &_SWAP_2: Greater Than or EQual
ELSE                       ;&_GTEQ_1 &_SWAP_2: ELSE clause
POP             &_GTEQ_1   ;&_GTEQ_1 &_SWAP_2: POP top stack element
    f_push      1          ;#--- PUSHB_1    1          ;&_SWAP_2: PUSH Bytes
EIF                        ;1 &_SWAP_2: End IF
IF              &_GTEQ_1   ;&_GTEQ_1 &_SWAP_2: IF test
ROLL            &_SWAP_2 &_arg_3 &_arg_4 ;&_SWAP_2: ROLL the top three stack elements
    f_push      4          ;#--- PUSHB_1    4          ;&_ROLL_1 &_ROLL_2 &_ROLL_3: PUSH Bytes
MINDEX          &_4        ;4 &_ROLL_1 &_ROLL_2: Move the INDEXed element to the top of the stack
MD[grid]        &_MINDEX_1 &_ROLL_1 ;&_MINDEX_1 &_ROLL_1 &_ROLL_2: Measure Distance
SWAP            &_MD_1 &_ROLL_2 ;&_MD_1 &_ROLL_2 &_ROLL_3: SWAP the top two elements on the stack
ROLL            &_SWAP_1 &_SWAP_2 &_ROLL_3 ;&_SWAP_1 &_SWAP_2 &_ROLL_3: ROLL the top three stack elements
SWAP            &_ROLL_1 &_ROLL_2 ;&_ROLL_1 &_ROLL_2 &_ROLL_3: SWAP the top two elements on the stack
DUP             &_SWAP_1   ;&_SWAP_1 &_SWAP_2 &_ROLL_3: DUPlicate top stack element
ROLL            &_DUP_1 &_DUP_2 &_SWAP_2 ;&_DUP_1 &_DUP_2 &_SWAP_2: ROLL the top three stack elements
MD[grid]        &_ROLL_1 &_ROLL_2 ;&_ROLL_1 &_ROLL_2 &_ROLL_3: Measure Distance
ROLL            &_MD_1 &_ROLL_3 &_ROLL_3 ;&_MD_1 &_ROLL_3 &_ROLL_3: ROLL the top three stack elements
SWAP            &_ROLL_1 &_ROLL_2 ;&_ROLL_1 &_ROLL_2 &_ROLL_3: SWAP the top two elements on the stack
SUB             &_SWAP_1 &_SWAP_2 ;&_SWAP_1 &_SWAP_2 &_ROLL_3: SUBtract
SHPIX           &_SUB_1 &_ROLL_3 ;&_SUB_1 &_ROLL_3: SHift point by a PIXel amount
ELSE                       ;: ELSE clause
POP             &_arg_3    ;: POP top stack element
POP             &_arg_4    ;: POP top stack element
POP             &_arg_5    ;: POP top stack element
POP             &_arg_6    ;: POP top stack element
EIF                        ;  : End IF
ELSE                       ;: ELSE clause
POP             &_1        ;1 &_SWAP_2: POP top stack element
POP             &_SWAP_2   ;&_SWAP_2: POP top stack element
POP             &_arg_3    ;: POP top stack element
POP             &_arg_4    ;: POP top stack element
POP             &_arg_5    ;: POP top stack element
EIF                        ;  : End IF
ENDF                       ;: END Function definition
#ARG_COUNT=4:
#RET_COUNT=0: 
#------------------
    f_push      16         ;#--- PUSHB_1    16         ;: PUSH Bytes
FDEF &_16       ;16: Function DEFinition
DUP             &_arg_1    ;: DUPlicate top stack element
MDRP[rp0,min,white] &_DUP_1    ;&_DUP_1 &_DUP_2: Move Direct Relative Point
    f_push      18         ;#--- PUSHB_1    18         ;&_DUP_2: PUSH Bytes
CALL            &_18 &_DUP_2 &_arg_2 ;18 &_DUP_2: CALL function
ENDF                       ;: END Function definition
#ARG_COUNT=2:
#RET_COUNT=0: 
#------------------
    f_push      17         ;#--- PUSHB_1    17         ;: PUSH Bytes
FDEF &_17       ;17: Function DEFinition
DUP             &_arg_1    ;: DUPlicate top stack element
MDRP[rp0,white] &_DUP_1    ;&_DUP_1 &_DUP_2: Move Direct Relative Point
    f_push      18         ;#--- PUSHB_1    18         ;&_DUP_2: PUSH Bytes
CALL            &_18 &_DUP_2 &_arg_2 ;18 &_DUP_2: CALL function
ENDF                       ;: END Function definition
#ARG_COUNT=2:
#RET_COUNT=0: 
#------------------
    f_push      18         ;#--- PUSHB_1    18         ;: PUSH Bytes
FDEF &_18       ;18: Function DEFinition
DUP             &_arg_1    ;: DUPlicate top stack element
MDAP[rnd]       &_DUP_1    ;&_DUP_1 &_DUP_2: Move Direct Absolute Point
    f_push      7          ;#--- PUSHB_1    7          ;&_DUP_2: PUSH Bytes
CALL            &_7        ;7 &_DUP_2: CALL function
NOT             &_f7_retval_1 ;&_f7_retval_1 &_DUP_2: logical NOT
IF              &_NOT_1    ;&_NOT_1 &_DUP_2: IF test
DUP             &_DUP_2    ;&_DUP_2: DUPlicate top stack element
DUP             &_DUP_1    ;&_DUP_1 &_DUP_2: DUPlicate top stack element
GC[orig]        &_DUP_1    ;&_DUP_1 &_DUP_2 &_DUP_2: Get Coordinate projected onto the projection vector
SWAP            &_GC_1 &_DUP_2 ;&_GC_1 &_DUP_2 &_DUP_2: SWAP the top two elements on the stack
GC[cur]         &_SWAP_1   ;&_SWAP_1 &_SWAP_2 &_DUP_2: Get Coordinate projected onto the projection vector
SUB             &_GC_1 &_SWAP_2 ;&_GC_1 &_SWAP_2 &_DUP_2: SUBtract
ROUND[White]    &_SUB_1    ;&_SUB_1 &_DUP_2: ROUND value
ROLL            &_ROUND_1 &_DUP_2 &_arg_2 ;&_ROUND_1 &_DUP_2: ROLL the top three stack elements
DUP             &_ROLL_1   ;&_ROLL_1 &_ROLL_2 &_ROLL_3: DUPlicate top stack element
GC[orig]        &_DUP_1    ;&_DUP_1 &_DUP_2 &_ROLL_2: Get Coordinate projected onto the projection vector
SWAP            &_GC_1 &_DUP_2 ;&_GC_1 &_DUP_2 &_ROLL_2: SWAP the top two elements on the stack
GC[cur]         &_SWAP_1   ;&_SWAP_1 &_SWAP_2 &_ROLL_2: Get Coordinate projected onto the projection vector
SWAP            &_GC_1 &_SWAP_2 ;&_GC_1 &_SWAP_2 &_ROLL_2: SWAP the top two elements on the stack
SUB             &_SWAP_1 &_SWAP_2 ;&_SWAP_1 &_SWAP_2 &_ROLL_2: SUBtract
ROUND[White]    &_SUB_1    ;&_SUB_1 &_ROLL_2 &_ROLL_3: ROUND value
ADD             &_ROUND_1 &_ROLL_2 ;&_ROUND_1 &_ROLL_2 &_ROLL_3: ADD
DUP             &_ADD_1    ;&_ADD_1 &_ROLL_3: DUPlicate top stack element
IF              &_DUP_1    ;&_DUP_1 &_DUP_2 &_ROLL_3: IF test
DUP             &_DUP_2    ;&_DUP_2 &_ROLL_3: DUPlicate top stack element
ABS             &_DUP_1    ;&_DUP_1 &_DUP_2 &_ROLL_3: ABSolute value
DIV             &_ABS_1 &_DUP_2 ;&_ABS_1 &_DUP_2 &_ROLL_3: DIVide
SHPIX           &_DIV_1 &_ROLL_3 ;&_DIV_1 &_ROLL_3: SHift point by a PIXel amount
ELSE                       ;: ELSE clause
POP             &_arg_3    ;: POP top stack element
POP             &_arg_4    ;: POP top stack element
EIF                        ;  : End IF
ELSE                       ;: ELSE clause
POP             &_arg_2    ;: POP top stack element
POP             &_arg_3    ;: POP top stack element
EIF                        ;  : End IF
ENDF                       ;: END Function definition
#ARG_COUNT=2:
#RET_COUNT=0: 
#------------------
    f_push      19         ;#--- PUSHB_1    19         ;: PUSH Bytes
FDEF &_19       ;19: Function DEFinition
DUP             &_arg_1    ;: DUPlicate top stack element
ROLL            &_DUP_1 &_DUP_2 &_arg_2 ;&_DUP_1 &_DUP_2: ROLL the top three stack elements
DUP             &_ROLL_1   ;&_ROLL_1 &_ROLL_2 &_ROLL_3: DUPlicate top stack element
ROLL            &_DUP_1 &_DUP_2 &_ROLL_2 ;&_DUP_1 &_DUP_2 &_ROLL_2: ROLL the top three stack elements
SDPVTL[orthog]  &_ROLL_1 &_ROLL_2 ;&_ROLL_1 &_ROLL_2 &_ROLL_3: Set Dual Projection Vector To Line
DUP             &_ROLL_3   ;&_ROLL_3 &_ROLL_3: DUPlicate top stack element
    f_push      3          ;#--- PUSHB_1    3          ;&_DUP_1 &_DUP_2 &_ROLL_3: PUSH Bytes
CINDEX          &_3        ;3 &_DUP_1 &_DUP_2: Copy the INDEXed element to the top of the stack
MD[orig]        &_CINDEX_1 &_DUP_1 ;&_CINDEX_1 &_DUP_1 &_DUP_2: Measure Distance
ABS             &_MD_1     ;&_MD_1 &_DUP_2 &_ROLL_3: ABSolute value
SWAP            &_ABS_1 &_DUP_2 ;&_ABS_1 &_DUP_2 &_ROLL_3: SWAP the top two elements on the stack
ROLL            &_SWAP_1 &_SWAP_2 &_ROLL_3 ;&_SWAP_1 &_SWAP_2 &_ROLL_3: ROLL the top three stack elements
SPVTL[orthog]   &_ROLL_1 &_ROLL_2 ;&_ROLL_1 &_ROLL_2 &_ROLL_3: Set Projection Vector To Line
    f_push      32         ;#--- PUSHB_1    32         ;&_ROLL_3: PUSH Bytes
LT              &_32 &_ROLL_3 ;32 &_ROLL_3: Less Than
IF              &_LT_1     ;&_LT_1: IF test
ALIGNRP         &_arg_3    ;: ALIGN to Reference Point
ELSE                       ;: ELSE clause
MDRP[grey]      &_arg_3    ;: Move Direct Relative Point
EIF                        ;  : End IF
ENDF                       ;: END Function definition
#ARG_COUNT=3:
#RET_COUNT=0: 
#------------------
    f_push      20         ;#--- PUSHB_1    20         ;: PUSH Bytes
FDEF &_20       ;20: Function DEFinition
    f_push      64 1 64 0  ;#--- PUSHB_4    0 64 1 64  ;: PUSH Bytes
WS              &_64 &_1   ;64 1 64: Write Store
WS              &_64 &_0   ;64 0: Write Store
SVTCA[x-axis]              ;: Set freedom and projection Vectors To Coordinate Axis
MPPEM                      ;: Measure Pixels Per EM
    f_push      4096       ;#--- PUSHW_1    4096       ;&_MPPEM_1: PUSH Words
MUL             &_4096 &_MPPEM_1 ;4096 &_MPPEM_1: MULtiply
SVTCA[y-axis]              ;&_MUL_1: Set freedom and projection Vectors To Coordinate Axis
MPPEM                      ;&_MUL_1: Measure Pixels Per EM
    f_push      4096       ;#--- PUSHW_1    4096       ;&_MPPEM_1 &_MUL_1: PUSH Words
MUL             &_4096 &_MPPEM_1 ;4096 &_MPPEM_1 &_MUL_1: MULtiply
DUP             &_MUL_1    ;&_MUL_1 &_MUL_1: DUPlicate top stack element
ROLL            &_DUP_1 &_DUP_2 &_MUL_1 ;&_DUP_1 &_DUP_2 &_MUL_1: ROLL the top three stack elements
DUP             &_ROLL_1   ;&_ROLL_1 &_ROLL_2 &_ROLL_3: DUPlicate top stack element
ROLL            &_DUP_1 &_DUP_2 &_ROLL_2 ;&_DUP_1 &_DUP_2 &_ROLL_2: ROLL the top three stack elements
NEQ             &_ROLL_1 &_ROLL_2 ;&_ROLL_1 &_ROLL_2 &_ROLL_3: Not EQual
IF              &_NEQ_1    ;&_NEQ_1 &_ROLL_3 &_ROLL_3: IF test
DUP             &_ROLL_3   ;&_ROLL_3 &_ROLL_3: DUPlicate top stack element
ROLL            &_DUP_1 &_DUP_2 &_ROLL_3 ;&_DUP_1 &_DUP_2 &_ROLL_3: ROLL the top three stack elements
DUP             &_ROLL_1   ;&_ROLL_1 &_ROLL_2 &_ROLL_3: DUPlicate top stack element
ROLL            &_DUP_1 &_DUP_2 &_ROLL_2 ;&_DUP_1 &_DUP_2 &_ROLL_2: ROLL the top three stack elements
GT              &_ROLL_1 &_ROLL_2 ;&_ROLL_1 &_ROLL_2 &_ROLL_3: Greater Than
IF              &_GT_1     ;&_GT_1 &_ROLL_3 &_ROLL_3: IF test
SWAP            &_ROLL_3 &_ROLL_3 ;&_ROLL_3 &_ROLL_3: SWAP the top two elements on the stack
DIV             &_SWAP_1 &_SWAP_2 ;&_SWAP_1 &_SWAP_2: DIVide
DUP             &_DIV_1    ;&_DIV_1: DUPlicate top stack element
    f_push      0          ;#--- PUSHB_1    0          ;&_DUP_1 &_DUP_2: PUSH Bytes
SWAP            &_0 &_DUP_1 ;0 &_DUP_1 &_DUP_2: SWAP the top two elements on the stack
WS              &_SWAP_1 &_SWAP_2 ;&_SWAP_1 &_SWAP_2 &_DUP_2: Write Store
ELSE                       ;&_DUP_2: ELSE clause
DIV             &_DUP_2 &_arg_1 ;&_DUP_2: DIVide
DUP             &_DIV_1    ;&_DIV_1: DUPlicate top stack element
    f_push      1          ;#--- PUSHB_1    1          ;&_DUP_1 &_DUP_2: PUSH Bytes
SWAP            &_1 &_DUP_1 ;1 &_DUP_1 &_DUP_2: SWAP the top two elements on the stack
WS              &_SWAP_1 &_SWAP_2 ;&_SWAP_1 &_SWAP_2 &_DUP_2: Write Store
EIF                        ;&_DUP_2: End IF
DUP             &_DUP_2    ;&_DUP_2: DUPlicate top stack element
    f_push      64         ;#--- PUSHB_1    64         ;&_DUP_1 &_DUP_2: PUSH Bytes
GT              &_64 &_DUP_1 ;64 &_DUP_1 &_DUP_2: Greater Than
IF              &_GT_1     ;&_GT_1 &_DUP_2: IF test
    f_push      0 32 0     ;#--- PUSHB_3    0 32 0     ;&_DUP_2: PUSH Bytes
RS              &_0        ;0 32 0: Read Store
MUL             &_RS_1 &_32 ;&_RS_1 32 0: MULtiply
WS              &_MUL_1 &_0 ;&_MUL_1 0 &_DUP_2: Write Store
    f_push      1 32 1     ;#--- PUSHB_3    1 32 1     ;&_DUP_2: PUSH Bytes
RS              &_1        ;1 32 1: Read Store
MUL             &_RS_1 &_32 ;&_RS_1 32 1: MULtiply
WS              &_MUL_1 &_1 ;&_MUL_1 1 &_DUP_2: Write Store
    f_push      32         ;#--- PUSHB_1    32         ;&_DUP_2: PUSH Bytes
MUL             &_32 &_DUP_2 ;32 &_DUP_2: MULtiply
    f_push      25         ;#--- PUSHB_1    25         ;&_MUL_1: PUSH Bytes
NEG             &_25       ;25 &_MUL_1: NEGate
JMPR            &_NEG_1    ;&_NEG_1 &_MUL_1: JuMP Relative
POP             &_MUL_1    ;&_MUL_1: POP top stack element
EIF                        ;  : End IF
ELSE                       ;: ELSE clause
POP             &_arg_1    ;: POP top stack element
POP             &_arg_2    ;: POP top stack element
EIF                        ;  : End IF
ENDF                       ;: END Function definition
#ARG_COUNT=0:
#RET_COUNT=0: 
#------------------
    f_push      21         ;#--- PUSHB_1    21         ;: PUSH Bytes
FDEF &_21       ;21: Function DEFinition
    f_push      1          ;#--- PUSHB_1    1          ;: PUSH Bytes
RS              &_1        ;1: Read Store
MUL             &_RS_1 &_arg_1 ;&_RS_1: MULtiply
SWAP            &_MUL_1 &_arg_2 ;&_MUL_1: SWAP the top two elements on the stack
    f_push      0          ;#--- PUSHB_1    0          ;&_SWAP_1 &_SWAP_2: PUSH Bytes
RS              &_0        ;0 &_SWAP_1 &_SWAP_2: Read Store
MUL             &_RS_1 &_SWAP_1 ;&_RS_1 &_SWAP_1 &_SWAP_2: MULtiply
SWAP            &_MUL_1 &_SWAP_2 ;&_MUL_1 &_SWAP_2: SWAP the top two elements on the stack
ENDF                       ;&_SWAP_1 &_SWAP_2: END Function definition
#ARG_COUNT=2:
#RET_COUNT=2: &_SWAP_2 &_SWAP_1
#RET_STACK: &_SWAP_2 &_SWAP_1
#------------------
FDEF 22
#check distance 
#1.s1,s4 between grid/orig if lt/gt 24/48 then shift left/right s1
#2.s0,s1 between grid/orig if lt/gt 64/42 then shift left/right s1,s3,sx
#ARG:s0 s1 s3 sx
#START                      ;s0 s1 s3 sx
CINDEX  3                   ;s3 s0 s1 s3 sx
CINDEX  3                   ;s1 s3 s0 s1 s3 sx
MD[grid]    &_s1 &_s3       ;mdg s0 s1 s3 sx
CINDEX  4                   ;s3 mdg s0 s1 s3 sx
CINDEX  4                   ;s1 s3 mdg s0 s1 s3 sx
MD[orig]    &_s1 &_s3       ;mdo mdg s0 s1 s3 sx
SUB &_mdo &_mdg             ;sub s0 s1 s3 sx
DUP                         ;sub sub s0 s1 s3 sx
LT  -24 &_sub               ;sub s0 s1 s3 sx
IF  &_lt                    ;sub s0 s1 s3 sx
    CINDEX  3               ;s1 sub s0 s1 s3 sx
    SHPIX -64 &_s1          ;sub s0 s1 s3 sx
EIF
GT  48 &_sub                ;gt s0 s1 s3 sx
IF  &_gt                    ;s0 s1 s3 sx
    CINDEX  2               ;s1 s0 s1 s3 sx
    SHPIX 64 &_s1           ;s0 s1 s3 sx
EIF
#
#START                      ;s0 s1 s3 sx
CINDEX  2                   ;s1 s0 s1 s3 sx
CINDEX  2                   ;s0 s1 s0 s1 s3 sx
MD[grid]    &_s0 &_s1       ;mdg s0 s1 s3 sx
CINDEX  3                   ;s1 mdg s0 s1 s3 sx
MINDEX  3                   ;s0 s1 mdg s1 s3 sx
MD[orig]    &_s0 &_s1       ;mdo mdg s1 s3 sx
SUB     &_mdo &_mdg         ;sub s1 s3 sx
DUP                         ;sub sub s1 s3 sx
GT      42 &_sub            ;gt sub s1 s3 sx
IF      &_gt                ;sub s1 s3 sx
    POP &_sub               ;s1 s3 sx
    SLOOP   3 #F#           ;
    SHPIX   -64 #F#            ;
ELSE                        ;sub s1 s3 sx
    LT  -56 &_sub            ;lt s1 s3 sx
    IF  &_lt                ;s1 s3 sx
        SLOOP   3 #F#       ;
        SHPIX   64 #F#         ;
    ELSE                    ;s1 s3 sx
        POP
        POP
        POP
    EIF
EIF
ENDF
#ARG_COUNT=4:
#RET_COUNT=0:
#------------------
FDEF 23
#test gap(grid) of s4,sx, if < orig or < 48 then move left s3,s4
#ARG:s3 s4 sx
#START:                     ;s3 s4 sx
CINDEX  3                   ;sx s3 s4 sx
CINDEX  3                   ;s4 sx s3 s4 sx
MD[grid]    &_s4 &_sx       ;mdg s3 s4 sx
MINDEX  4                   ;sx mdg s3 s4
CINDEX  4                   ;s4 sx mdg s3 s4
MD[orig]    &_s4 &_sx       ;mdo mdg s3 s4
LT  &_mdo &_mdg             ;lt s3 s4
IF  &_lt                    ;s3 s4
    SHPIX -64 &_s3          ;s4
    SHPIX -64 &_s4          ;
ELSE
    POP
    POP
EIF
ENDF
#ARG_COUNT=3:
#RET_COUNT=0:
#------------------
FDEF 24
#measure ppem, if > 42 then RTDG else RDTG
#ARG:0
MPPEM
GT  41  &_mppem
IF  &_gt
    RTDG
EIF
ENDF
#ARG_COUNT=0:
#RET_COUNT=0:
#------------------
"""

#----------------------------------------
#DRY HEAD
#ENABLE DRY HEAD FOR BOOK
dh_dstr = "14+3 15+3 16+3 "
def dh1(*l): #dry head
    d = {}
    for s in l:
        d[s-1] = dh_dstr
        d[s+1] = swap_dstr(dh_dstr)
    return f_dstr_dict(d)
#    return f_dstr_dict({
#        s-1: "15+4 16+3 17+3 18+3 ",
#        s+1: "15-4 16-3 17-3 18-3 " })

def dh2(*l): #dry head
    d = {}
    for s in l:
        d[s-1] = swap_dstr(dh_dstr)
        d[s+1] = dh_dstr
    return f_dstr_dict(d)
#    return f_dstr_dict({
#        s-1: "15-4 16-3 17-3 18-3 ",
#        s+1: "15+4 16+3 17+3 18+3 " })
#DISABLE DRY HEAD FOR BOLD
def dh1(*l):
    return ""
def dh2(*l):
    return ""


#----------------------------------------
def dx(s,x):
    return """
SHPIX   %s %s
""" % (x,s)

#================================================
def vbc1(s,li=[]):
    return pl(""
        , mirp0rg("vbase_shoot",s)
        , f_ip(li)
        )

def tvbc(s,li=[]):  #thai vbase curve
    return pl(""
        , mirp0rg("tvbase_shoot",s)
        , f_ip(li)
        )

def tvblu(s,li=[]):
    return pl(""
        , mirprg("tvheight_lu",s)
        , f_ip(li)
        )

def tvblum(s,li=[]):
    return pl(""
        , mirp0rg("tvheight_lu",s)
        , f_ip(li)
        )

def tvtc2(s,li=[]): #thai vtop curve
    return pl(""
        , mirp0rg("tvheight_shoot",s,"")
        , f_ip(li)
        )

def tvt2(s,li=[]):
    return pl(""
        , 'SROUND 74', mirprg("tvheight",s), 'RTG'
        , f_ip(li)
        )

def vt2m(s,li=[]):
    return pl(""
        , mirp0rg("vheight",s,ds_vheight)
        , f_ip(li)
        )

def tvtpo(s,li=[]):
    return pl(""
        , mirprg("tvheight_po",s)
        , f_ip(li)
        )

def vtpom(s,li=[]):
    return pl(""
        , mirp0rg("vheight_po",s)
        , f_ip(li)
        )

def thbsara(s):
    return pl( 'RUTG', mdapr(s), 'RTG' )

def tvtsara(s):
    return mdapr(s,"12+8 15+8 ")

def tvtwanayuk(s):
    return mdapr(s,"12+8 14+8 15+8 17+8 ")


def tvtn(s, li=[]):
    return pl(""
        , 'SROUND 73', mirp0rg("tvheight_num",s,"21+8 "), 'RTG'
        , f_ip(li)
        )

def tvtnc(s, li=[]):
    return pl(""
        , mirp0rg("tvheight_num_shoot",s)
        , f_ip(li)
        )
#==================================================

def head_0(s,li,direction="+",dia="headdia", dsh_extra=""):
    #round head
    s,add1 = gen_alignrp(s)
    i1,addi1 = gen_alignrp(li[0],2)
    i2,addi2 = gen_alignrp(li[1],2)
    l = li[2:]
    reverse_dir = direction.replace('+','*').replace('-','+').replace('*','-')
    if dia == "head_sara":
        ds_dia = ds_head_sara
        stem = "head_sara_stem"
        ds_stem = ds_head_sara_stem
    else:
        ds_dia = ds_headdia
        stem = "headstem"
        ds_stem = ds_headstem
    if l:
        addip = f_ip(l)
    else:
        addip = ""
    if dsh_extra:
        add1_extra = f_dstr(s,dsh_extra)
    else:
        add1_extra = ""
    return pl(""
        #, 'SROUND 2'
        #, mirpmrb(stem,i1,ds_stem,direction)
        , mirpb(stem,i1,ds_stem,direction)
        , addi1
        , 'SROUND 69'
        , mirp0rg(dia,s,ds_dia,direction)
        , add1_extra
        , add1
        , addip
        , 'RTG'
        #, 'SROUND 2'
        #, mirpmrb(stem,i2,ds_stem,reverse_dir)
        , mirpb(stem,i2,ds_stem,reverse_dir)
        , addi2
        #, 'RTG'
        )

def head1(s,li,dsh_extra=""):
    #left to right
    return head_0(s,li,direction="+",dsh_extra=dsh_extra)

def head2(s,li,dsh_extra=""):
    #right to left
    li = [li[1],li[0]] + li[2:]
    return head_0(s,li,direction="-",dsh_extra=dsh_extra)

def headsara1(s,li,dsh_extra=""):
    return head_0(s,li,direction="+",dia="head_sara",dsh_extra=dsh_extra)

def headsara2(s,li,dsh_extra=""):
    li = [li[1],li[0]] + li[2:]
    return head_0(s,li,direction="-",dia="head_sara",dsh_extra=dsh_extra)



def xhead0(s2,s3,direction="+"):
    s2,add2 = gen_alignrp(s2,2)
    s3,add3 = gen_alignrp(s3,2)
    return pl(""
        , 'SROUND 2'
        , headstem_1(s2,direction=direction)
        , add2
        , 'SROUND 5'
        , hsph_1(s3,direction=direction)
        , add3
        , 'RTG'
        )


def xhead1(s1,s2,s3,dstr="28-8 ",direction="+"):
    s1,add1 = gen_alignrp(s1)
    return pl(""
        , 'SROUND 69'
        , mdrp0mrg(s1,dstr)
        , 'RTG'
        , add1
        , xhead0(s2,s3,direction)
        )

def xhead2(s1,s2,s3,dstr="",direction="-"):
    s1,add1 = gen_alignrp(s1)
    return pl(""
        , 'SROUND 70'
        , mdrp0rg(s1,dstr)
        , 'RTG'
        , add1
        , xhead0(s2,s3,direction)
        )


#================================================
def v_notch_ko_kai(s1,s1s,s2):
    return pl(""
        , mdrp0rg(s1,"23+8 ")
        , alignrp(s1s)
        , stem_notch_1(s2)
        , dx(s2,-8)
        )

def v_head_kho_khai(s1,li1, s2, s3,s4, li4, add1=""):
    return pl(""
        , tvtc2(s1,li1)
        , add1
        , tstemt_thin_2(s2)
        , mdrp0rg(s3)
        , head2(s4,li4)
        )

def v_head_kho_khuat(s1,s1s,li1, s2,s2s, s3,s4, s5,s6,li6 , add1=""):
    return pl(""
        , tvtc2(s1, li1)
        , alignrp(s1s)
        , add1
        , tstemt_2(s2)
        , shprp2(s2s)
#        , mdrp0mrg(s3,"9-3 10-3 11-3 12-3 17-3 16-3 18-3 19-3 20-3 21-3 ")
        , 'RUTG'
        , mdrp0mrg(s3)
        , 'RTG'
        , mdrpb(s4)
        , mdrp0rg(s5)
        , mdapr(s5)
        , head2(s6,li6)
        )

def v_top_kho_khwai(s1,li1,s2, s3,s4,li4,add1=""):
    if len(li4) > 3:
        add4 = f_dstr_dict({
            li4[2]:"14+2 15+2 16+2 ",
            li4[3]:"14-4 15-4 16-4 ",
            })
    else:
        add4 = ""
    return pl(""
        , tvtc2(s1,li1)
        , add1
        , tstemtc_thin_2(s2)
        , 'RUTG'
        , mdrp0rw(s3)
        , 'RTG'
        , head2(s4,li4)
        , add4
        )

def v_top_kho_khon(s1,s1s,li1, s2,s2s, s3,s4, s5,s6,li6):
    if len(li6) > 3:
        add6 = f_dstr_dict({
            li6[2]:"14+2 15+2 16+2 ",
            li6[3]:"14-4 15-4 16-4 ",
            })
    else:
        add6 = ""
    return pl(""
        , tvtc2(s1,li1)
        , alignrp(s1s)
        , tstemt_2(s2)
        , shprp2(s2s)
        , 'RUTG'
        , mdrp0rg(s3)
        , 'RTG'
        , tstemt_sara_2(s4)
        , mdrp0mrw(s5)
        , mdapr(s5)
        , head2(s6,li6)
        , add6
        )
        
def v_top_ro_rua(s1,li1, s2, s3,s4,s5,s6):
    return pl(""
        , tvtc2(s1,li1)
        , tstemtc_thin_2(s2)
        , 'RTDG'
        , mdrp0rg(s3)
        , 'RTG'
        , tstemt_1(s4)
        , srp0(s1)
        , mdrp0g(s5)
        , tstemt_2(s6)
        )

#================================================
#new point reference
#f0,r0,...: use tuple to align multiple points

def trs_no_nu(r1,r2, h1,h2,li, r0):
    #thai rear stem of no nu
    return pl(""
        , mdapr(r0)
        , mdrp0mrw(h2)
        , head2(h1,li)
        , f_dstr(h2,"12+4 13+6 ")
        , mdrp0rg(r1)
        , tstemw_1(r2)
        )


#================================================
def h_edge(s0, s1, s2 ,sx, ds1="", ds2="", dsx="", min2=True):
    s1,add1 = gen_alignrp(s1)
    s2,add2 = gen_alignrp(s2)
    sx,addx = gen_alignrp(sx)
    if add1:    add1 = pl(srp0(s1),add1)
    if add2:    add2 = pl(srp0(s2),add2)
    if addx:    addx = pl(srp0(sx),addx)
    if min2:
        fxx2 = mdrp0mrw
    else:
        fxx2 = mdrprw
    return pl(""
        , mdapr(sx)
        , fxx2(s2)
        , mdrp0rg(s1)
        , 'CALL 22 %s %s %s %s' % (s0,s1,s2,sx,)
        , f_dstr(s1,ds1)
        , add1
        , f_dstr(s2,ds2)
        , add2
        , f_dstr(sx,dsx)
        , addx
        )

def h_main_1(s0, s1,fx12,s2, sx, ds1="",dsx=""):
    s1,add1 = gen_alignrp(s1)
    s2,add2 = gen_alignrp(s2,a=2)
    sx,addx = gen_alignrp(sx)
    if addx:    addx = pl(srp0(sx),addx)
    return pl(""
        , mdapr(sx)
        , mdrp0mrw(s2)
        , fx12(s1)
        , mdapr(s1)
        , fx12(s2)
        , 'CALL 23 %s %s %s' % (s1,s2,sx)
        , 'CALL 22 %s %s %s %s' % (s0,s1,s2,sx,)
        , srp0(s1)
        , f_dstr(s1,ds1)
        , add1
        , fx12(s2)
        , add2
        , f_dstr(sx,dsx)
        , addx
        )

def h_main_10(s0, s1,fx12,s2, s3, sx, ds1="",ds3="",dsx="",min3=True):
    s1,add1 = gen_alignrp(s1)
    s2,add2 = gen_alignrp(s2,a=2)
    s3,add3 = gen_alignrp(s3)
    sx,addx = gen_alignrp(sx)
    if add3:    add3 = pl(srp0(s3),add3)
    if addx:    addx = pl(srp0(sx),addx)
    if min3:
        fxx3=mdrp0mrw
    else:
        fxx3=mdrp0rw
    return pl(""
        , mdapr(sx)
        , fxx3(s3)
        , mdrp0rg(s1)
        , 'CALL 22 %s %s %s %s' % (s0,s1,s3,sx,)
        , srp0(s1)
        , f_dstr(s1,ds1)
        , add1
        , fx12(s2)
        , add2
        , f_dstr(s3,ds3)
        , add3
        , f_dstr(sx,dsx)
        , addx
        )

def h_main_01(s0, s1, s2,fx23,s3, sx, ds1="",ds2="",dsx="",min3=True):
    s1,add1 = gen_alignrp(s1)
    s2,add2 = gen_alignrp(s2)
    s3,add3 = gen_alignrp(s3,a=2)
    sx,addx = gen_alignrp(sx)
    if add1:    add1 = pl(srp0(s1),add1)
    if add3:    add3 = pl(srp0(s3),add3)
    if addx:    addx = pl(srp0(sx),addx)
    if min3:
        fxx3=mdrp0mrw
        fcheck3 = 'CALL 23 %s %s %s' % (s2,s2,sx)
    else:
        fxx3=mdrp0rw
        fcheck3 = ''
    return pl(""
        , mdapr(sx)
        , fxx3(s3)
        , mdrp0rg(s2)
        , fx23(s3)
        , fcheck3
        , srp0(s3)
        , mdrp0rg(s1)
        , mdapr(s1)
        , 'CALL 22 %s %s %s %s' % (s0,s1,s2,sx,)
        , f_dstr(s1,ds1)
        , add1
        , srp0(s2)
        , f_dstr(s2,ds2)
        , add2
        , fx23(s3)
        , add3
        , f_dstr(sx,dsx)
        , addx
        )

def h_main_2(s0, s1,fx12,s2, s3,fx34,s4, sx, ds1="",ds3="",dsx=""):
    s1,add1 = gen_alignrp(s1)
    s2,add2 = gen_alignrp(s2,a=2)
    s3,add3 = gen_alignrp(s3)
    s4,add4 = gen_alignrp(s4,a=2)
    sx,addx = gen_alignrp(sx)
    return pl(""
        , mdapr(sx)
        , mdrp0mrw(s4)
        , mdrp0mrb(s3)
        , fx34(s4)
        , 'CALL 23 %s %s %s' % (s3,s4,sx,)
        , srp0(s4)
        , mdrp0g(s1)
        , mdapr(s1)
        , 'CALL 22 %s %s %s %s' % (s0,s1,s3,sx,)
        , srp0(s1)
        , f_dstr(s1,ds1)
        , add1
        , fx12(s2)
        , add2
        , srp0(s3)
        , f_dstr(s3,ds3)
        , add3
        , 'UTP %s' % (s4,)
        , fx34(s4)
        , add4
        , srp0(sx)
        , f_dstr(sx,dsx)
        , addx
        , srp0(s1)
        )

#================================================
def vet_base(fx_cvt0,st,s1,fx12,s2):    #stem top
    return pl(""
        , 'CALL 24'
        , fx_cvt0(s1)
        , "RTG"
        , fx12(s2)
        )

def vet_a(s1,s2):
    return vet_base(evheight_shoot0_1,-1,s1,estemtc_2,s2)

def vet_C(s1,s2):
    return vet_base(ecvheight_shoot0_1,-1,s1,ecstemtc_2,s2)

def vet_n(st,s1,s2):
    s1,add1 = gen_alignrp(s1)
    s2,add2 = gen_alignrp(s2,2)
    return pl(""
        , evheight0_1(st)
        , 'CALL 24'
        , evheight_shoot0_1(s1)
        , add1
        , 'RTG'
        , estemtc_2(s2)
        , add2
        )

def vet_t(s1,s2):
    s1,add1 = gen_alignrp(s1)
    s2,add2 = gen_alignrp(s2,2)
    return pl(""
        , evheight0_1(s1)
        , add1
        , estemt_2(s2)
        , add2
        )

def veb_base(s0, fx_cvt0,s1,fx12,s2):   #stem base
    s1,add1 = gen_alignrp(s1)
    s2,add2 = gen_alignrp(s2,2)
    return pl(""
        , mdapr(s0)
        , 'CALL 24'     #if ppem>41 then rtdg
        , fx_cvt0(s1)
        , add1
        , 'RTG'
        , fx12(s2)
        , add2
        )

def veb_a(s0,s1,s2):
    return veb_base(s0,evbase_shoot0_1,s1,estemt_1,s2)

def veb_b(s0,s1,s2):
    return veb_base(s0,evbase_shoot0_1,s1,estemtc_1,s2)

def veb_C(s0,s1,s2):
    return veb_base(s0,evbase_shoot0_1,s1,ecstemtc_1,s2)

#================================================
def thw0(f0, f1,f2, r1,r2, r0, fround=71, fstem='tstemw',rstem='tstemw', ds1="",ds3="",dsx=""):
    #thai horizontal walk: ko_kai,
    #return u_x2(f0, f1,fstem,f2, r1,rstem,r2, r0, fround=fround)
    return pl(""
        , h_main_2(f0, f1,tstemw_1,f2, r1,tstemw_1,r2, r0,ds1=sum_dstr(ds1),ds3=sum_dstr(ds3),dsx=dsx)
        )

def thw1(f0, f1,f2,f3, f4,f5, r1,r2, r0, fround=69, ds1="",ds3="",dsx=""):
    #thai horizontal walk: tho_thahan,
    fx4,temp = gen_alignrp(f4)
    return pl(""
        , thw0(f0, f4,f5, r1,r2, r0, fround, ds1=ds1,ds3=ds3,dsx=dsx)
        , srp0(fx4)
        , xhead1(f1,f2,f3)
        )

def thw2(f0, f1,f2, f3,f4,f5, r1,r2, r0, fround=69, ds1="",ds3="",dsx=""):
    #pho_phung
    fx1,temp = gen_alignrp(f1)
    return pl(""
        , thw0(f0, f1,f2, r1,r2, r0, ds1=ds1,ds3=ds3,dsx=dsx)
        , srp0(fx1)
        , xhead2(f3,f4,f5)
        )

def thw3(f0, f1,f2,li12, f3,f4, f5,f6, r1,r2, r0, fround=73, dsh_extra="",i56=-1, ds1="",ds3="",dsx=""):
    #kho_khai
    fx0,temp = gen_alignrp(f0)
    f1,addf1 = gen_alignrp(f1)
    fx3,temp = gen_alignrp(f3)
    f5,addf5 = gen_alignrp(f5)
    f6,addf6 = gen_alignrp(f6,2)
    rx1,temp = gen_alignrp(r1)
    if i56 >= 0:
        addi56 = f_ip([i56])
    else:
        addi56 = ""
    return pl(""
        , thw0(f0, f3,f4, r1,r2, r0, fround, ds1=sum_dstr(ds1),ds3=ds3,dsx=dsx)
        , ip_round(f0,f3, f1)
        , addf1
        , head1(f2,li12,dsh_extra=dsh_extra)
        , 'SROUND 10'
        , ip_round(fx3,rx1,f5)
        , addf5
        , 'RTG'
        , tstemw_1(f6)
        , addi56
        , addf6
        )

#================================================
def th_ko_kai(s1, s2,s3, s4,s5, s0=-1):
    if s0 >= 0:
        ips0 = pl( add_ip(s0,s1, [s2]), srp0(s2) )
    else:
        ips0 = pl( srp0(s1), mdrp0g(s2) )
    return pl(""
        , ips0
        , mdrpg(s3)
        , tstemw0_1(s4)
        , mdrpg(s5)
        )

def th_kho_khwai(s1, s2,s3,i23, s4,s5,li45, s6):
    return pl(""
        , srp0(s1)
        , mdrp0rg(s2)
        , tstemw_1(s3)
        , f_ip([i23])
#        , srp0(s6)
#        , mdrp0mrw(s5)
#        , head2(s5,li45)
        , ip_round(s1,s6,s4)
        , mdapr(s4,"13+8 ")
        , head1(s5,li45)
        )

#================================================
pseudo_code_dict = {

    'exclam':
        packline(""
        , h_main_1(10, 6,estemw_1,8, 11)
        , srp0(6)
        , mdrpg(2)
        , srp0(8)
        , mdrpg(3)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , mdrp0rg(3)
        , mdrp0mrw(4)
        , ecvheight0_1(8)
        , iy()
        ),

    'quotedbl':
        packline(""
        , h_main_2(12, 2,estemw_1,4, 8,estemw_1,10, 13)
        , ix()
        #y
        , sy()
        , ecvheight_shoot0_1(10)
        , alignrp(4)
        , mdrprg(6)
        , shprp2(0)
        , iy()
        ),

    'numbersign':
        packline(""
        , mdapr(7)
        , alignrp(11)
        , mdrp0rg(25)
        , alignrp(21)
        , f_ip([14,18,5,1])
        , mdrp0mrw(29)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , alignrp(4)
        , mdrp0rg(19)
        , alignrp(15)
        , f_ip([21,25])
        , mdapr(21)
        , alignrp(17)
        , alignrp(13)
        , estemw_2(22)
        , shprp2(29)
        , shprp2(10)
        , mdapr(25)
        , alignrp(28)
        , alignrp(9)
        , estemw_2(26)
        , shprp2(2)
        , shprp2(6)
        , iy()
, sx()
, fo_mdrp(5,14,5,[4])
, fp_mdrp(5,14,4,[15])
, fp_mdrp(5,14,5,[6,9,10,13])
, fp_mdrp(4,15,4,[3,31,30,16])
, fo_mdrp(1,18,1,[0])
, fp_mdrp(1,18,0,[19])
, fp_mdrp(1,18,1,[2,28,29,17])
, fp_mdrp(0,19,0,[27,24,23,20])
        ),

    'dollar':
        packline(""
        , h_main_2(48, 5,estemw_1,6, 44,estemwc_1,30, 49)
        , srp0(5)
        , mdrp0g(13)
        , estemwc_1(38)
        , srp0(44)
        , mdrp0g(23)
        , estemw_1(22)
        , ip_round(5,44,9)
        , alignrp(1)
        , alignrp(34)
        , alignrp(16)
        , mdrpg(47)
        , shprp2(33)
        , shprp2(26)
        , shprp2(18)
        , ix()
        #y
        , sy()
        , mdapr(33)
        , alignrp(2)
        , mdrpg(0)
        , estemtc_1(41)
        , shprp2(9)
        #
        , mdapr(19)
        , alignrp(16)
        , mdrpg(18)
        , estemtc_2(26)
        , shprp2(35)
        , add_ip(19,33,[2,6])
        , add_ip(19,41,[34,27])
        , add_ip(26,33,[47,10])
        , iy()
        ),

    'percent':
        packline(""
        , h_main_2(52, 31,estemtc_thin_1,49, 19,estemtc_thin_1,13, 53)
        , srp0(31)
        , mdrp0g(37)
        , mdrp0rg(43)
        , mdapr(43)
        , estemtc_thin_1(37)
        , srp0(13)
        , mdrp0rg(7)
        , mdapr(7)
        , estemtc_thin_1(25)
        , add_ip(31,13,[1,2])
        , ix()
, fp_mdrp(1,2,1,[0])
        #y
        , sy()
        , mdapr(0)
        , mdrprg(3)
        , 'CALL 24'
        , mdrp0rg(4)
        , estem_174_1(16)
        , mdrp0rg(10)
        , estem_174_2(22)
        , srp0(3)
        , mdrp0rg(34)
        , estem_174_2(46)
        , mdrp0rg(28)
        , estem_174_1(40)
        , 'RTG'
        , iy()
        ),

    'ampersand':
        packline(""
        , h_main_2(54, 3,ecstemwc_1,51, 21,ecstemw_1,22, 55)
        , srp0(3)
        , mdrp0rg(9)
        , estemwc_1(41)
        , mdrp0rg(35)
        , estemwc_1(15)
        , add_ip(3,21,[6,47])
        , add_ip(51,22,[18,24])
        , add_ip(3,22,[32,48,19,29])
        , ix()
        #y
        , sy()
        , veb_b(54,0,44)
        , 'CALL 24'
        , ecvheight_shoot0_1(12)
        , srp2(54)
        , f_ip([21])
        , estemt_2(38)
        , add_ip(12,44,[32,19])
        , add_ip(38,0,[48,29])
        , add_ip(12,0,[6,18,47,24])
        , iy()
        ),

    'quotesingle':
        packline(""
        , h_main_1(6, 2,estemwc_1,4, 7)
        , ix()
        #y
        , sy()
        , ecvheight_shoot0_1(4)
        , mdrprg(0)
        , iy()
        ),

    'parenleft':
        packline(""
        , h_main_10(14, 4,estemwc_1,11, (0,8), 15)
        , srp0(0)
        , estemtc_2(1)
        , shprp2(7)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , mdrprg(8)
        , iy()
        ),

    'parenright':
        packline(""
        , h_main_10(14, (1,7),estemtc_1,(0,8), 11, 15)
        , srp0(11)
        , estemwc_2(4)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , mdrprg(8)
        , iy()
        ),

    'asterisk':
        packline(""
        , mdapr(14)
        , ix()
        #y
        , sy()
        , mdapr(15)
        , iy()
        ),

    'plus':
        packline(""
        , h_main_1(12, (1,5),ecstemtc_1,(11,7), 13)
        , srp0(1)
        , mdrpg(3)
        , srp0(11)
        , mdrpg(10)
        , ix()
        #y
        , sy()
        , mdapr(10)
        , alignrp(2)
        , mdrpg(0)
        , ecstemtc_1(9)
        , shprp2(5)
        , mdrpg(7)
        , iy()
        ),

    'comma':
        packline(""
        , h_main_1(11, 5,estem_276_1,7, 12)
        , srp0(7)
        , mdrpg(4)
        , ix()
        #y
        , sy()
        , mdapr(4)
        , estem_230_1(7)
        , mdrpg(0)
        , iy()
        ),

    'hyphen':
        packline(""
        , h_edge(4, 1,3, 5)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , ecstemtc_1(3)
        , iy()
        ),

    'period':
        packline(""
        , h_main_1(4, 1,estem_276_1,3, 5)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , estem_230_1(3)
        , iy()
        ),

    'slash':
        packline(""
        , mdapr(1)
        , mdrpg(0)
        , mdapr(3)
        , mdrpg(2)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , mdapr(3)
        , iy()
        ),

    'zero':
        packline(""
        , h_main_2(24, 3,estemwc_1,21, 15,estemw_1,9, 25)
        , ix()
        #y
        , sy()
        , veb_C(24,0,12)
        , vet_C(6,18)
        , iy()
        ),

    'one':
        packline(""
        , h_main_01(11, 5, (1,9),estemw_1,10, 12)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , ecvheight0_1(10)
        , mdrp0g(6)
        , ecstemtc_2(5)
        , iy()
        ),

    'two':
        packline(""
#        , h_main_2(30, 15,ecstemw_1,14, 8,ecstemwc_1,21, 31)
#        , srp0(15)
#        , mdrp0rg(1)
#        , mdrpg(28,ds_slant)
, h_main_01(30, 1, 8,estemwc_1,21, 31)
, srp0(1)
, mdrpg(28,ds_slant)
, mdrp0g(15)
, estemw_1(14)
        , srp0(21)
        , mdrpg(29)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , estemt_1(29)
        , ecvheight_shoot0_1(18)
        , srp2(0)
        , f_ip([14])
        , estemtc_2(11)
        , add_ip(18,29,[5])
        , add_ip(11,0,[24])
        , iy()
        ),

    'three':
        packline(""
        , h_main_2(43, 3,estemw_1,4, 10,estemwc_1,40, 44)
        , srp0(3)
        , mdrp0rg(28)
        , estemw_1(27)
        , srp0(10)
        , mdrp0g(21)
        , estemwc_1(34)
        , ip_round(3,10,15)
        , ix()
        #y
        , sy()
        , veb_C(43,0,7)
        , vet_C(31,24)
        , ip_round(31,7,18)
        , mdrpg(13)
        , f_ip([37])
        , add_ip(31,0,[27,4])
        , iy()
        ),

    'four':
        packline(""
        , h_edge(14, 3, 9, 15)
        , ip_round(3,9,1)
        , alignrp(11)
        , alignrp(5)
        , estemw_1(10)
        , shprp2(6)
        , srp0(10)
        , mdrpg(9)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , ecvheight0_1(6)
        , srp2(0)
        , f_ip([8])
        , mdapr(8)
        , alignrp(11)
        , alignrp(4)
        , estemt_2(9)
        , shprp2(2)
        , iy()
, sx()
, fo_mdrp(4,5,4,[13])
, sx()
, f_dstr(13,ds_slant)
, sy()
, fp_mdrp(4,5,13,[12])
        ),

    'five':
        packline(""
        , h_main_2(29, 3,estemw_1,4, 10,estemwc_1,26, 30)
        , srp0(3)
        , mdrpg(16)
        , mdrpg(17)
        , srp0(26)
        , mdrpg(19)
        , ix()
        #y
        , sy()
        , veb_C(29,0,7)
        , ecvheight0_1(18)
        , estemt_2(19)
        , ip_round(18,7,23)
        , estemtc_2(13)
        , iy()
, sx()
, fo_mdrp(16,17,16,[15,21])
, sx()
, f_dstr(15,ds_slant)
, f_dstr(21,ds_slant)
, fp_mdrp(16,17,21,[20])
        ),

    'six':
        packline(""
        , h_main_2(37, 3,estemwc_1,16, 28,estemwc_1,22, 38)
        , srp0(16)
        , mdrpg(34)
        , srp0(28)
        , mdrp0g(10)
        , estemw_1(9)
        , ix()
        #y
        , sy()
        , veb_C(37,0,25)
        , vet_C(6,13)
        , ip_round(6,25,19)
        , estemtc_2(31)
        , add_ip(6,0,[10])
        , iy()
        ),

    'seven':
        packline(""
        , h_edge(11, 5, 8, 12)
        , ip_round(5,8,1)
        , estemwc_1(0)
        , srp0(8)
        , mdrpg(4)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , ecvheight0_1(7)
        , estemt_2(8)
        , shprp2(4)
        , iy()
        ),

    'eight':
        packline(""
        , h_main_2(48, 3,estemwc_1,45, 39,estemwc_1,21, 49)
        , srp0(3)
        , mdrp0g(9)
        , estemwc_1(33)
        , srp0(39)
        , mdrp0g(27)
        , estemwc_1(15)
        , ix()
        #y
        , sy()
        , veb_C(48,0,36)
        , vet_C(12,30)
        , ip_round(12,36,24)
        , estemtc_2(42)
        , f_ip([6,18])
        , iy()
        ),

    'nine':
        packline(""
        , h_main_2(37, 16,estemwc_1,34, 10,estemwc_1,22, 38)
        , srp0(10)
        , mdrpg(28)
        , srp0(16)
        , mdrp0g(3)
        , estemw_1(4)
        , ix()
        #y
        , sy()
        , veb_C(37,0,7)
        , vet_C(19,31)
        , ip_round(0,31,13)
        , estemtc_1(25)
        , add_ip(19,0,[4])
        , iy()
        ),

    'colon':
        packline(""
        , h_main_1(8, (1,5),estem_276_1,(3,7), 9)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , estem_230_1(3)
        , mdapr(4)
        , estem_230_1(7)
        , iy()
        ),

    'semicolon':
        packline(""
        , h_main_1(15, (5,12),estem_276_1,(7,14), 16)
        , srp0(7)
        , mdrpg(4)
        , ix()
        #y
        , sy()
        , mdapr(4)
        , estem_230_1(7)
        , mdapr(11)
        , estem_230_1(14)
        , iy()
        ),

    'less':
        packline(""
        , h_edge(7, 1, (0,4), 8)
        , srp0(1)
        , mdrpg(5)
        , ix()
        #
        , sy()
        , mdapr(0)
        , mdapr(3)
        , iy()
        ),

    'equal':
        packline(""
        , h_edge(8, (1,5), (3,7), 9)
        , ix()
        #
        , sy()
        , mdapr(0)
        , estemtc_1(3)
        , mdapr(4)
        , estemtc_1(7)
        , iy()
        ),

    'greater':
        packline(""
        , h_edge(7, (0,3), 6, 8)
        , srp0(6)
        , mdrpg(2)
        , ix()
        #
        , sy()
        , mdapr(0)
        , mdapr(4)
        , iy()
        ),

    'question':
        packline(""
        , h_main_2(28, 17,ecstemw_1,16, 10,ecstemwc_1,23, 29)
        , ip_round(17,10,1)
        , estem_276_1(3)
        , mdrp0g(5)
        , ecstemw_1(4)
        , ix()
        #
        , sy()
        , mdapr(0)
        , estem_2300_1(3)
        , mdrp0mrw(4)
        , mdapr(20)
        , ecstemtc_2(13)
        , add_ip(20,0,[16])
        , iy()
        ),

    'at':
        packline(""
        , h_main_2(66, 3,estemtc_1,44, 38,estemtc_1,9, 67)
        , ip_round(3,38,21)
        , estemw_1(63)
        , ip_round(21,38,28)
        , mdrpg(57)
        , mdrpg(15)
        , estemw0_1(29)
        , mdrpg(30)
        , srp0(38)
        , mdrp0g(50)
        , mdrpg(51)
        , ix()
        #y
        , sy()
        , 'CALL 24'
        , mdapr(0)
        , 'RTG'
        , estemtc_1(47)
        , mdapr(18)
        , estemtc_1(54)
        , 'CALL 24'
        , mdrp0rg(12)
        , 'RTG'
        , estemtc_1(35)
        , mdapr(28)
        , 'CALL 24'
        , mdrp0rg(24)
        , 'RTG'
        , estemtc_2(60)
        , srp0(28)
        , 'CALL 24'
        , mdrp0rg(6)
        , 'RTG'
        , estemtc_2(41)
        , add_ip(6,0,[50])
        , iy()
        ),

    'A':
        packline(""
        , h_edge(11, 5, 0, 12, min2=False)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , alignrp(4)
        , ecvheight0_1(7)
        , ip_round(7,0,8)
        , ecstemt_2(2)
        , iy()
, sx()
, fo_mdrp(5,6,5,[4])
, fo_mdrp(0,7,0,[1])
, sx()
, f_dstr(4,ds_slant)
, f_dstr(1,ds_slant,direction='-')
, sy()
, fp_mdrp(5,6,4,[9])
, sx()
, fp_mdrp(5,6,4,[3,10])
, fp_mdrp(0,7,1,[2,8])
        ),

    'B':
        packline(""
        , h_main_2(33, 1,ecstemw_1,(31,22), 27,ecstemwc_1,12, 34)
        , srp0(27)
        , mdrp0g(18)
        , estemwc_1(6)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , ecstemt_1(24)
        , ecvheight0_1(3)
        , ecstemt_2(21)
        , ip_round(3,24,15)
        , ecstemt_2(30)
        , f_ip([9])
        , iy()
        ),

    'C':
        packline(""
        , h_main_2(26, 3,ecstemwc_1,16, (22,10),ecstemw_1,(23,9), 27)
        , ix()
        #y
        , sy()
        , veb_C(26,0,19)
        , vet_C(6,13)
        , add_ip(6,0,[10,22])
        , iy()
        ),

    'D':
        packline(""
        , h_main_2(18, 1,ecstemw_1,16, 12,ecstemwc_1,6, 19)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , ecstemt_1(9)
        , ecvheight0_1(3)
        , ecstemt_2(15)
        , iy()
        ),

    'E':
        packline(""
        , h_main_10(12, 1,ecstemw_1,(9,5), (0,4), 13)
        , srp0(0)
        , mdrpg(8)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , ecstemt_1(11)
        , ecvheight0_1(3)
        , ecstemt_2(4)
        , ip_round(3,11,7,"15+8 ")
        , ecstemt_2(8)
        , iy()
        ),

    'F':
        packline(""
        , h_main_10(10, 1,ecstemw_1,(9,5), 4, 11)
        , srp0(4)
        , mdrpg(8)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , ecvheight0_1(3)
        , ecstemt_2(4)
        , ip_round(3,0,7,"15+8 ")
        , ecstemt_2(8)
        , iy()
        ),

    'G':
        packline(""
        , h_main_2(30, 3,ecstemwc_1,16, 22,ecstemw_1,27, 31)
        , ip_round(16,22,24)
        , srp0(22)
        , mdrp0g(10)
        , ecstemw_1(9)
        , ix()
        #y
        , sy()
        , veb_C(30,0,19)
        , vet_C(6,13)
        , ip_round(6,19,25)
        , ecstemt_2(24)
        , iy()
        ),

    'H':
        packline(""
        , h_main_2(12, 5,ecstemw_1,(3,7), (1,9),ecstemw_1,11, 13)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , alignrp(4)
        , ecvheight0_1(11)
        , alignrp(7)
        , ip_round(11,0,9)
        , ecstemt_2(2)
        , iy()
        ),

    'I':
        packline(""
#        , h_main_1(12, 3,ecstemw_1,9, 13,ds1="15-8 ")
#, h_main_10(12, 3,ecstemw_1,9, 11, 13)
#        , srp0(3)
, mdapr(3)
        , mdrpg(2)
        , shprp2(5)
#        , srp0(9)
, ecstemw0_1(9)
#        , mdrpg(11)
#        , shprp2(8)
, mdrp0g(11)
, alignrp(8)
, mdrpmrw(13)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , ecstemt_1(11)
        , shprp2(3)
        , ecvheight0_1(7)
        , ecstemt_2(8)
        , shprp2(4)
        , iy()
        ),

    'J':
        packline(""
        , h_main_2(18, 3,ecstemw_1,4, 10,ecstemw_1,14, 19)
        , srp0(10)
        , mdrpg(12)
        , ix()
        #y
        , sy()
        , veb_C(18,0,7)
        , ecvheight0_1(14)
        , ecstemt_2(11)
        , add_ip(0,14,[4])
        , iy()
        ),

    'K':
        packline(""
        , h_main_10(12, 5,ecstemw_1,(3,7), 10, 13)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , alignrp(4)
        , ecvheight0_1(10)
        , alignrp(7)
        , iy()
, sx()
, fo_mdrp(9,8,10,[9])
, sx()
, f_dstr(9,ds_slant,direction='-')
, fp_mdrp(9,8,10,[11,2])
, fo_mdrp(0,11,0,[1])
, sx()
, f_dstr(1,ds_slant,direction='-')
, fp_mdrp(0,11,1,[2])
, sy()
, fp_mdrp(9,8,10,[2,3])
, sx()
, fp_mdrp(0,11,1,[2])
        ),

    'L':
        packline(""
        , h_main_10(6, 1,ecstemw_1,3, 5, 7)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , ecstemt_1(5)
        , ecvheight0_1(3)
        , iy()
        ),

    'M':
        packline(""
        , h_main_2(13, 7,ecstemw_1,5, 1,ecstemw_1,12, 14)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , alignrp(6)
        , ecvheight0_1(12)
        , alignrp(9)
        , iy()
, sx()
, fo_mdrp(10,9,10,[4])
, fo_mdrp(10,11,10,[3])
, sy()
, f_dstr(10,ds_slant)
, fp_mdrp(10,9,4,[5])
, fp_mdrp(10,11,3,[2])
, sy()
, f_dstr(5,ds_slant,direction="-")
, f_dstr(2,ds_slant,direction="-")
        ),

    'N':
        packline(""
        , h_main_2(10, 4,ecstemw_1,(2,6), (1,7),ecstemw_1,9, 11)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , alignrp(3)
        , ecvheight0_1(9)
        , alignrp(6)
        , iy()
, fo_mdrp(6,7,6,[2])
, fo_mdrp(1,2,1,[7])
, sy()
, f_dstr(7,ds_slant)
, f_dstr(2,ds_slant,direction="-")
        ),

    'O':
        packline(""
        , h_main_2(24, 3,ecstemwc_1,21, 15,ecstemwc_1,9, 25)
        , ix()
        #y
        , sy()
        , veb_C(24,0,12)
        , vet_C(6,18)
        , iy()
        ),

    'P':
        packline(""
        , h_main_2(20, 1,ecstemw_1,(10,18), 14,ecstemwc_1,6, 21)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , ecvheight0_1(3)
        , ecstemt_2(17)
        , ip_round(3,0,11)
        , ecstemt_2(9)
        , iy()
        ),

    'Q':
        packline(""
        , h_main_2(55, 3,ecstemwc_1,38, 32,ecstemwc_1,9, 56)
        , add_ip(3,9,[6,35,26,50,44,0,14,20])
        , add_ip(3,32,[47])
        , add_ip(38,9,[53,12])
        , ix()
        #y
        , sy()
        , veb_C(55,(0,20),44)
        , vet_C(6,35)
        , ip_round(6,44,26)
        , ecstemt_thin_2(50)
        , srp0(20)
        , ecstemt_thin_1(14)
        , iy()
        ),

    'R':
        packline(""
        , h_main_2(23, 5,ecstemw_1,(3,21), 17,ecstemwc_1,10, 24)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , alignrp(4)
        , ecvheight0_1(7)
        , ecstemt_2(20)
        , ip_round(3,0,14)
        , ecstemt_2(2)
        , f_ip([13])
        , iy()
, sx()
, fo_mdrp(0,13,0,[1])
, sx()
, f_dstr(1,ds_slant,direction='-')
, fp_mdrp(0,13,1,[2])
        ),

    'S':
        packline(""
        , h_main_2(40, 3,estemw_1,4, 10,estemwc_1,37, 41)
        , srp0(3)
        , mdrp0g(17)
        , estemwc_1(30)
        , srp0(10)
        , mdrp0g(24)
        , estemw_1(23)
        , ix()
        #y
        , sy()
        , veb_C(40,0,7)
        , vet_C(20,27)
        , add_ip(20,7,[34])
        , add_ip(27,0,[13])
        , add_ip(20,0,[24,4])
        , iy()
        ),

    'T':
        packline(""
#        , mdapr(9)
#        , mdrp0mw(6)
#        , mdrp0g(7)
#        , mdrp0rg(1)
#        , mdapr(1)
#        , ecstemw0_1(7)
#        , mdrpg(6)
#        , srp0(1)
#        , mdrpg(3)
#        , 'CALL 22 8 3 6 9'
#        , ip_round(3,6,1)
#        , ecstemw_1(7)
, h_main_10(8, 1,ecstemw_1,7, 6, 9)
, srp0(1)
, mdrpg(3)
, srp0(7)
, mdrpg(6)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , ecvheight0_1(5)
        , ecstemt_2(6)
        , shprp2(2)
        , iy()
        ),

    'U':
        packline(""
        , h_main_2(18, 3,ecstemw_1,5, 12,ecstemw_1,14, 19)
        , ix()
        #y
        , sy()
        , veb_C(18,0,9)
        , ecvheight0_1(14)
        , alignrp(5)
        , iy()
        ),

    'V':
        packline(""
        , h_edge(7, 2, 6, 8, min2=False)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , ecvheight0_1(6)
        , alignrp(3)
        , iy()
, sx()
, fo_mdrp(2,1,2,[3])
, fo_mdrp(6,0,6,[5])
, sx()
, f_dstr(3,ds_slant)
, f_dstr(5,ds_slant,direction="-")
, sy()
, fp_mdrp(2,1,3,[4])
        ),

    'W':
        packline(""
        , h_edge(13, 5, 12, 14, min2=False)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , alignrp(3)
        , ecvheight0_1(12)
        , alignrp(9)
        , alignrp(6)
        , iy()
, sx()
, fo_mdrp(5,4,5,[6])
, fo_mdrp(12,0,12,[11])
, sx()
, f_dstr(6,ds_slant)
, f_dstr(11,ds_slant,direction="-")
, sy()
, fp_mdrp(5,4,6,[7])
, fp_mdrp(12,0,11,[10])
, sy()
#, f_dstr(2,ds_slant,direction="-")
, fp_mdrp(7,8,3,[2])
        ),

    'X':
        packline(""
        , h_edge(12, 4, 0, 13, min2=False)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , alignrp(3)
        , ecvheight0_1(10)
        , alignrp(7)
        , iy()
, sx()
, fo_mdrp(4,9,4,[3])
, fo_mdrp(0,7,0,[1])
, sx()
, f_dstr(3,ds_slant)
, f_dstr(1,ds_slant,direction="-")
, fp_mdrp(1,6,0,[7,11])
, fp_mdrp(3,10,4,[9,5])
, sy()
, fp_mdrp(4,9,4,[5,8])
, fp_mdrp(3,10,3,[2,11])
        ),

    'Y':
        packline(""
#        , mdapr(10)
#        , mdrp0w(7)
#        , mdrp0g(8)
#        , mdrp0rg(1)
#        , mdapr(1)
#        , mdrpg(3)
#        , 'CALL 22 9 3 7 10'
#        , ip_round(3,7,1)
#        , ecstemw0_1(8)
#        , mdrpg(7)
, h_main_10(9, 1,ecstemw_1,8, 7, 10)
, srp0(1)
, mdrpg(3)
, srp0(8)
, mdrpg(7)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , ecvheight0_1(7)
        , alignrp(4)
        , iy()
, sx()
, fo_mdrp(3,2,3,[4])
, fo_mdrp(7,8,7,[6])
, sx()
, f_dstr(4,ds_slant)
, f_dstr(6,ds_slant,direction="-")
, sy()
, fp_mdrp(3,2,4,[5])
        ),

    'Z':
        packline(""
        , h_edge(10, 1, 7, 11)
        , srp0(1)
        , mdrpg(4)
        , srp0(7)
        , mdrpg(9)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , ecstemt_1(9)
        , shprp2(2)
        , ecvheight0_1(6)
        , ecstemt_2(3)
        , shprp2(7)
        , iy()
, sx()
, fo_mdrp(2,3,2,[8])
, fo_mdrp(7,8,7,[3])
, sx()
, f_dstr(8,ds_slant)
, f_dstr(3,ds_slant,direction="-")
        ),

    'bracketleft':
        packline(""
        , h_edge(8, 1, (7,3), 9)
        , srp0(1)
        , estemw_1(5)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , estemt_1(7)
        , mdapr(3)
        , estemt_2(4)
        , iy()
        ),

    'backslash':
        packline(""
        , mdapr(2)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , mdapr(3)
        , iy()
, sx()
, fo_mdrp(2,1,2,[3])
        ),

    'bracketright':
        packline(""
        , h_edge(8, (1,5), 7, 9)
        , srp0(7)
        , estemw_2(3)
        , ix()
        #y
        , sy()
        , mdapr(1)
        , estemt_1(2)
        , mdapr(6)
        , estemt_2(5)
        , iy()
        ),

    'asciicircum':
        packline(""
        , h_edge(7, 4, 0, 8)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , alignrp(3)
        , mdapr(6)
        , iy()
, sx()
, fo_mdrp(4,5,4,[3])
, fo_mdrp(0,6,0,[1])
, sy()
, fp_mdrp(4,5,3,[2])
        ),

    'underscore':
        packline(""
        , h_edge(4, 1, 3, 5, min2=False)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , mdrpmb(3)
        , iy()
        ),

    'grave':
        packline(""
        , mdapr(0)
        , ix()
        #y
        , sy()
        , mdapr(3)
        , mdrpmb(0)
        , iy()
        ),

    'a':
        packline(""
        , h_main_2(46, 9,estemwc_1,43, (36,15,3),estemw_1,29, 47)
        , srp0(9)
        , mdrp0g(23)
        , estemw_1(22)
        , ix()
        #y
        , sy()
        , veb_a(1,6,33)
        , vet_a(26,19)
        , srp2(1)
        , f_ip([22])
        , add_ip(26,33,[13])
        , add_ip(19,6,[39])
        , iy()
        ),

    'b':
        packline(""
        , h_main_2(29, 1,estemw_1,(4,26,0), 20,estemwc_1,10, 30)
        , ix()
        #y
        , sy()
        , veb_b(0,13,17)
        , evheight_b0_1(3)
        , vet_a(7,23)
        , iy()
        ),

    'c':
        packline(""
        , h_main_2(26, 3,estemwc_1,16, (22,10),estemw_1,(23,9), 27)
        , ix()
        #y
        , sy()
        , veb_b(26,0,19)
        , vet_a(6,13)
        , add_ip(6,26,[10,22])
        , iy()
        ),

    'd':
        packline(""
        , h_main_2(29, 8,estemwc_1,26, (14,20,2),estemw_1,16, 30)
        , ix()
        #y
        , sy()
        , veb_b(1,5,17)
        , evheight_b0_1(15)
        , vet_a(11,23)
        , iy()
        ),

    'e':
        packline(""
        , h_main_2(28, 3,estemw_1,(11,27), 21,estemwc_1,9, 29, ds1="18-8 ")
        , srp0(21)
        , mdrp0rg(17)
        , estemw_1(18)
        , ix()
        #y
        , sy()
        , veb_b(28,0,14)
        , vet_a(6,24)
        , add_ip(6,28,[21,17])
        , 'SROUND 74'
        , mdapr(21)
        , 'RTG'
        , estemt_2(10)
        , iy()
        ),

    'f':
        packline(""
#        , h_main_1(22, (1,5),estemw_1,(21,17), 23, ds1="9-8 10-8 11-8 12-8 13-8 14-8 15-8 17-8 ")
, h_main_10(22, (1,5),estemw_1,(21,17), 20, 23)
        , srp0(1)
        , mdrpg(3)
        , srp0(21)
        , mdrpg(20)
        , mdrprg(12)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , vet_t((18,5),(21,2))
        , 'CALL 24'
        , mdrp0rg(9)
        , 'RTG'
        , estemtc_2(14)
        , iy()
        ),

    'g':
        packline(""
        , h_main_2(41, 3,estemwc_1,38, (25,32,9),estemw_1,11, 42)
        , srp0(3)
        , mdrp0g(18)
        , estemw_1(19)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , estemtc_1(29)
        , 'CALL 24'
        , mdrp0rg(15)
        , 'RTG'
        , f_ip([19])
        , estemtc_1(22)
        , vet_n(11,6,35)
        , iy()
        ),

    'h':
        packline(""
        , h_main_2(20, 10,estemw_1,(8,13), 1,estemw_1,19, 21)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , alignrp(9)
        , evheight_b0_1(12)
        , vet_a(16,5)
        , iy()
        ),

    'i':
        packline(""
        , h_main_1(8, (1,5),estemw_1,(3,7), 9)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , evheight0_1(3)
        , mdrp0mrw(4,"20-8 21-8 22-8 ")
        , mdrp0mb(7)
        , iy()
        ),

    'j':
        packline(""
        , h_main_1(18, (8,16),estemw_1,(10,17), 19)
        , srp0(8)
        , mdrp0g(3)
        , ix()
        #y
        , sy()
        , mdapr(18)
        , 'CALL 24'
        , mdrp0rg(0)
        , 'RTG'
        , estemtc_1(5)
        , evheight0_1(10)
        , mdrp0mrw(14,"20-8 21-8 22-8 ")
        , mdrp0mb(17)
        , iy()
        ),

    'k':
        packline(""
        , h_main_10(12, 5,estemw_1,(3,7), 10, 13)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , alignrp(4)
        , evheight_b0_1(7)
        , evheight0_1(10)
        , iy()
, sx()
, fo_mdrp(10,11,10,[9])
, sx()
, f_dstr(9,ds_slant,direction="-")
, srp0(10)
, mdrpg(0)
, fp_mdrp(9,8,10,[11])
, sx()
, fo_mdrp(0,11,0,[1])
, sx()
, f_dstr(1,ds_slant,direction="-")
, sy()
, fp_mdrp(9,8,10,[2,3])
, sx()
, fp_mdrp(0,11,1,[2])
        ),

    'l':
        packline(""
        , h_main_1(4, 1,estemw_1,3, 5)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , evheight_b0_1(3)
        , iy()
        ),

    'm':
        packline(""
        , mdapr(36)
        , mdrp0mw(34)
        , estemw_2(1)
        , mdapr(1)
        , estemw_1(34)
        , 'CALL 23 1 34 36'
        , srp0(1)
        , mdrp0rg(10)
        , mdrp0rg(19)
        , 'CALL 22 35 19 1 36'
        , f_dstr(19,"11+8 12+8 15-8 18-8 21-8 22-8 25+8 28+8 29+8 32+8 ")
        , srp0(19)
        , estemw_1(17)
        , shprp2(21)
#        , mdrp0rg(10,"15+8 ")
, ip_round(19,1,10)
        , estemw_1(8)
        , f_ip([28])
#        , f_dstr(1,"20-8 21-8 ")
        , srp0(1) 
        , estemw_1(34)
        , ix()
        #y
        , sy() 
        , mdapr(0)
        , alignrp(9)
        , alignrp(18)
        , vet_n(21,(25,31),(14,5))
        , iy()
        ),  

    'n':
        packline(""
        , h_main_2(20, 10,estemw_1,(8,13), 1,estemw_1,19, 21)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , alignrp(9)
        , vet_n(12,16,5)
        , iy()
        ),

    'o':
        packline(""
        , h_main_2(24, 3,estemwc_1,21, 15,estemwc_1,9, 25)
        , ix()
        #y
        , sy()
        , veb_b(24,0,12)
        , vet_a(6,18)
        , iy()
        ),

    'p':
        packline(""
        , h_main_2(29, 1,estemw_1,(16,3,26), 20,estemwc_1,10, 30)
        , ix()
        #y
        , sy()
        , veb_b(29,13,17)
        , vet_n(3,7,23)
        , evheight_p0_1(1)
        , iy()
        ),

    'q':
        packline(""
        , h_main_2(29, 8,estemwc_1,26, (1,20,14),estemw_1,16, 30)
        , ix()
        #y
        , sy()
        , veb_b(29,5,17)
        , vet_n(15,11,23)
        , evheight_p0_1(1)
        , iy()
        ),

    'r':
        packline(""
#        , h_main_1(16, 1,estemw_1,(15,3), 17, ds1="9-8 11-8 12-8 14-8 15-8 ")
#        , mdrpg(9)
, h_main_10(16, 1,estemw_1,(15,3), 10, 17)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , vet_n(3,7,12)
        , iy()
        ),

    's':
        packline(""
        , f_dstr(37,"15-8 17-8 ")
        , h_main_2(36, 3,estemw_1,4, 10,estemwc_1,33, 37)
        , srp0(3)
        , mdrp0g(15)
        , estemwc_1(28)
        , srp0(10)
        , mdrp0g(22)
        , estemw_1(21)
        , ix()
        #y
        , sy()
        , veb_b(36,0,7)
        , vet_a(18,25)
        , add_ip(18,7,[30])
        , add_ip(25,0,[12])
        , add_ip(18,0,[22,4])
        , iy()
        ),

    't':
        packline(""
#        , h_main_1(22, (3,7),estemw_1,(13,9), 23, ds1="9-8 11-8 13-8 14-8 15-8 ")
, h_main_10(22, (3,7),estemw_1,(13,9), 11, 23)
        , srp0(3)
        , mdrpg(5)
        , srp0(13)
        , mdrpg(11)
        , mdrpg(20)
        , ix()
        #y
        , sy()
        , veb_a(22,0,17)
        , vet_t((10,7),(13,4))
        , mdrpg(9)
        , iy()
        ),

    'u':
        packline(""
        , h_main_2(20, 8,estemw_1,10, (17,1),estemw_1,19, 21)
        , ix()
        #y
        , sy()
        , veb_b(20,5,14)
        , evheight0_1(18)
        , alignrp(10)
        , iy()
        ),

    'v':
        packline(""
        , mdapr(2)
        , mdapr(8)
        , mdrpw(6)
        , add_ip(2,6,[4])
        , ix()
        #y
        , sy()
        , mdapr(0)
        , evheight0_1(6)
        , alignrp(3)
        , iy()
, sx()
, fo_mdrp(2,1,2,[3])
, fo_mdrp(6,0,6,[5])
, sx()
, f_dstr(3,ds_slant)
, f_dstr(5,ds_slant,direction="-")
, sy()
, fp_mdrp(2,1,3,[4])
        ),

    'w':
        packline(""
        , mdapr(5)
        , mdapr(12)
        , mdrprg(14)
        , add_ip(5,12,[7,2,10])
        , ix()
        #y
        , sy()
        , mdapr(0)
        , alignrp(3)
        , evheight0_1(12)
        , alignrp(9)
        , alignrp(6)
        , iy()
, sx()
, fo_mdrp(5,4,5,[6])
, fo_mdrp(12,0,12,[11])
, sx()
, f_dstr(6,ds_slant)
, f_dstr(11,ds_slant,direction="-")
, sy()
, fp_mdrp(5,4,6,[7])
, fp_mdrp(12,0,11,[10])
, fp_mdrp(7,8,3,[2])
#, sy()
#, f_dstr(2,ds_slant,direction="-")
        ),

    'x':
        packline(""
        , mdapr(4)
        , mdrpg(6)
        , mdapr(0)
        , mdrpg(10)
        , mdrprg(13)
        , add_ip(4,0,[2,8])
        , ix()
        #y
        , sy()
        , mdapr(0)
        , alignrp(3)
        , evheight0_1(10)
        , alignrp(7)
        , iy()
, sx()
, fo_mdrp(4,9,4,[3])
, fo_mdrp(0,7,0,[1])
, sx()
, f_dstr(3,ds_slant)
, f_dstr(1,ds_slant,direction="-")
, fp_mdrp(3,10,4,[9])
, fp_mdrp(1,6,0,[7])
, fp_mdrp(4,9,4,[5])
, fp_mdrp(0,7,0,[11])
, sy()
, fp_mdrp(3,10,3,[2])
, fp_mdrp(7,0,7,[8])
        ),

    'y':
        packline(""
        , mdapr(9)
        , mdapr(13)
        , mdrprg(18)
        , add_ip(9,13,[11])
        , ix()
        #y
        , sy()
        , mdapr(17)
        , 'CALL 24'
        , mdrp0rg(0)
        , estemtc_1(5)
        , evheight0_1(13)
        , alignrp(10)
        , iy()
, sx()
, fo_mdrp(9,8,9,[10])
, fo_mdrp(13,14,13,[12])
, sx()
, f_dstr(10,ds_slant)
, f_dstr(12,ds_slant,direction="-")
, sy()
, fp_mdrp(9,8,10,[11])
, sy()
, f_dstr(11,ds_slant,direction="-")
        ),

    'z':
        packline(""
        , mdapr(1)
        , mdrpg(4)
        , mdrp0rg(7)
        , mdrpg(9)
        , mdrpmrw(11)
        , ix()
        #y
        , sy()
        , mdapr(0)
        , estemt_1(9)
        , evheight0_1(6)
        , estemt_2(3)
        , iy()
, sx()
, fo_mdrp(2,3,2,[8])
, fo_mdrp(7,8,7,[3])
, sx()
, f_dstr(8,ds_slant)
, f_dstr(3,ds_slant,direction="-")
, sy()
, fp_mdrp(7,8,3,[2])
, fp_mdrp(2,3,7,[8])
        ),

    'uni0E01':      #KO KAI
        packline(""
        , thw0(25, 14,12, 1,24, 26)
        , th_ko_kai(14, 18,17, 8,9, s0=25)
        , add_ip(14,24,[5,21])
        , ix()
        #y
        , sy()
        , mdap(1)
        , alignrp(13)
        , tvtc2(21,[15,12,2,24, 18,8,17,9,10])
        , tstemt_2(5)
        , iy()
        ),

    'uni0E02':    #KHO KHAI
        packline(""
        , thw3(44, 19,13,[41,35,10], 1,27, 4,25, 29,31, 45)
        , ix()
        , dh2(15)
        #y
        , sy()
        , mdap(1)
        , tstemt_1(28)
        , tvt2(31)
        , v_head_kho_khai(22,[2,27,4,25], 7, 10,16,[32,38])
        , iy()
        , dh2(13)
        ),

    'uni0E03':    #KHO KHUAT
        packline(""
        , thw3(50, 23,17,[47,41,12], 1,33, 4,31, 35,37, 51, dsh_extra="")
        , add_ip(23,31, [26,27,28, 7,8,9])
        , ix()
        , dh1(14)
        , dh2(20)
        #y
        , sy()
        , mdap(1)
        , tstemt_1(34)
        , tvt2(37)
        , v_head_kho_khuat(28,26,[4,31,2,33], 7,9, 8,27, 14,20,[38,44])
        , iy()
        , dh2(17)
        ),

    'uni0E04':    #KHO KHWAI
        packline(""
        , thw0(55, 36,8, 1,42, 56, fround=68)
        , th_kho_khwai(36, 30,29,11, 14,20,[52,46,26], 1)
        , add_ip(36,42,[39,5])
        , ix()
        , dh1(17)
        , dh2(23)
        #y
        , sy()
        , mdap(1)
        , alignrp(29)
        , v_top_kho_khwai(39,[36,8,11,2,42],5, 17,23,[43,49,26,14])
        , dx(26,12)
        , dx(11,-16)
        , iy()
        , dh2(20)
        ),

    'uni0E05':    #KHO KHON
        packline(""
        , thw0(55, 36,8, 1,42, 56, fround=68)
        , th_kho_khwai(36, 30,29,11, 14,20,[52,46,26], 1)
        , add_ip(36,42,[38,39,40,4,5,6])
        , ix()
        , dh1(17)
        , dh2(23)
        #y
        , sy()
        , mdap(1)
        , alignrp(29)
        , v_top_kho_khon(40,38,[36,8,11,2,42],4,6, 5,39, 17,23,[43,49,26,14])
        , dx(26,12)
        , dx(11,-16)
        , iy()
        , dh2(20)
        ),

    'uni0E06':    #KHO RAKHANG
        packline(""
        , thw3(74, 35,29,[59,53,24], 13,45, 16,43, (47,1),49, 75, fround=74, dsh_extra="",ds1="14+8 ")
        , add_ip(35,43,[38,39,40,19,20,21])
        , srp0(13)
        , xhead1(8,71,65)
        , ix()
        , dh1(26,11)
        , dh2(32,5)
        #y
        , sy()
        , mdap(1)
        , tstemt_1(47)
        , tvt2(49)
        , v_head_kho_khuat(40,38,[16,43,14,45], 19,21, 20,39, 26,32,[50,56])
        , srp0(1)
        , tvbc(5)
        , head1(11,[62,68, 46,2])
        , iy()
        , dh2(29)
        , dh1(8)
        ),

    'uni0E07':    #NGO NGU
        packline(""
        , thw0(40, 4,5, 12,24, 41, fstem='ecstemw',ds1="13+8 ")
        , srp0(12)
        , xhead1(18,37,31)
        , ix()
        , dh1(21)
        , dh2(15)
        #y
        , sy()
        , mdapr(40)
        , tvtc2(21,[4,12,25])
        , head2(15,[28,34])
        , srp0(40)
        , tvbc(0)
        , tstemtc_1(9)
        , mdapr(4)
        , iy()
        , dh1(18)
        ),

    'uni0E08':    #CHO CHAN
        packline(""
        , thw0(52, 3,15, 22,36, 53)
        , srp0(3)
        , xhead1(9,49,43)
        , add_ip(3,36,[0,19])
        , add_ip(52,3,[30])
        , add_ip(30,36,[26,33])
        , ix()
        , dh1(12)
        , dh2(6)
        #y
        , sy()
        , mdap(52)
        , tvtc2(33,[29,3,16,22,37,23,36])
        , tstemt_2(26)
        , mdrp0rg(12,"12-8 ")
        , head2(6,[40,46])
        , srp0(52)
        , tvbc(0)
        , tstemt_1(19)
        , mdapr(29)
        , iy()
        , dh1(9)
        ),

    'uni0E09':    #CHO CHING
        packline(""
        , trs_no_nu(15,29, 39,33,[61,55], 65)
        , ip_front_stem(64, 1,'tstemw',(13,0), 29)
        , xhead1(7,49,43)
        , add_ip(64,1,[23])
        , add_ip(23,29,[26,19])
        , ix()
        , dh1(10)
        , dh2(4,36)
        #y
        , sy()
        , mdap(0)
        , tstemt_1(14)
        , tvtc2(26,[16,29,22])
        , tstemt_2(19)
        , mdapr(22)
        , mdrp0mrw(10)
        , head2(4,[40,46])
        , srp0(0)
        , tvbc(36)
        , head1(30,[52,58,39,15])
        , iy()
        , dh1(7)
        , dh2(33)
        ),

    'uni0E0A':    #CHO CHANG
        packline(""
        , thw3(56, 19,13,[53,47,10], 1,42, 4,25, 37,36, 57, i56=40)
        , srp0(4)
        , mdrpg(34)
        , dx(34,-8)
        , srp0(37)
        , mdrp0mrg(29)
        , tstemw_1(30)
        , ix()
        , dh2(16)
        #y
        , sy()
        , mdap(1)
        , tstemt_1(43)
        , v_head_kho_khai(22,[2,42,38,36,4,25,40,34], 7, 10,16,[44,50],
            add1=mdrpmrg(30))
        , f_dstr(25,"14-3 15-3 16-3 ")
        , iy()
        , dh2(13)
        ),

    'uni0E0B':    #SO SO
        packline(""
        , thw3(62, 23,17,[69,53,12], 1,48, 4,31, 43,42, 63, dsh_extra="",i56=46)
        , add_ip(23,31, [26,27,28,7,8,9])
        , srp0(4)
        , mdrpg(40)
        , dx(40,-8)
        , srp0(43)
        , mdrp0mrg(35)
        , tstemw_1(36)
        , ix()
        , dh1(14)
        , dh2(20)
        #y
        , sy()
        , mdap(1)
        , tstemt_1(49)
        , v_head_kho_khuat(28,26,[2,48,44,42,4,31,46,40], 7,9, 8,27, 14,20,[50,56],
            add1=mdrpmrg(36))
        , f_dstr(31,"14-3 15-3 16-3 ")
        , iy()
        , dh2(17)
        ),

    'uni0E0C':    #CHO_CHOE
        packline(""
#        , u_x3(73, 34,'tstemw',22, 11,'tstemw',44, 46,'tstemw',48, 74)
, h_main_2(73, 34,tstemw_1,22, 46,tstemw_1,48, 74)
, ip_round(34,46,11)
, tstemw_1(44)
        , srp0(34)
        , xhead2(28,52,58)
        , srp0(11)
        , 'SROUND 70'
        , mdrp0rg(8)
        , 'RTG'
        , head1(2,[70,64])
        , th_ko_kai(34, 38,37, 18,19, s0=73)
        #
        , add_ip(38,44,[41,15])
        , ix()
        , dh1(25)
        , dh2(31,5)
        #y
        , sy()
        , mdap(1)
        , tstemt_1(46)
        , tvt2(48)
        , tvtc2(41,[35,37,38,18,19,20, 12,44])
        , tstemt_2(15)
        , srp0(1)
        , tvbc(31)
        , alignrp(5)
        , head1((25,11),[(49,61),(55,67),45,2])
        , f_dstr(2,"14+3 15+3 16+3 ")
        , iy()
        , dh1(8)
        , dh2(28)
        ),

    'base.uni0E0D.descless':    #YO YING
        packline(""
#        , u_x3(51, 24,'tstemw',12, 1,'tstemw',34, 36,'tstemw',38, 52)
, h_main_2(51, 24,tstemw_1,12, 36,tstemw_1,38, 52)
, ip_round(24,36,1)
, tstemw_1(34)
        , srp0(24)
        , xhead2(18,42,48)
        #
        , add_ip(28,34,[31,5])
        , ix()
        , dh1(15)
        , dh2(21)
        #y
        , sy()
        , mdap(1)
        , tstemt_1(35)
        , tvt2(38)
        , tvtc2(31,[25,27,28, 8,9,10,12, 2,34])
        , tstemt_2(5)
        , srp0(1)
        , tvbc(21)
        , head1(15,[39,45])
        , iy()
        , dh2(18)
        ),

    'desc.uni0E0D':
        packline(""
        , thbsara(19)
        , mdrp0rg(6)
        , headsara1(12,[31,25])
        , ix()
        #y
        , sy()
        , mdap(34)
        , mdrp0mrw(9)
        , mdrprg(18)
        , headsara2(3,[22,28])
        , mdrp0rg(0)
        , tstemt_sara_1(15)
        , iy()
        ),

    'uni0E0E':    #DO CHADA
        packline(""
        , thw1(76, 38,63,57, 43,31, (20,1),53, 77)
        , th_ko_kai(43, 47,46, 27,29)
        , srp0(1)
        , mdrprg(68)
        , f_ip([13,18,3])
        , mdrp0rg(8)
        , tstemw_sara_1(73)
        , add_ip(47,53,[50,24])
        , dx(68,8)
        , dx(18,-8)
        , ix()
        , dh1(41,11)
        , dh2(35,5)
        #y
        , sy()
        , mdap(76)
        , tvtc2(50,[44,46,47, 27,28,29,31, 21,53])
        , tstemt_2(24)
        , srp0(76)
        , tvbc(35)
        , head1(41,[54,60])
        , srp0(76)
        , tvblum(5)
        , alignrp(1)
#        , 'RDTG'
#        , tstemt_sara_1(66)
#        , 'RTG'
#        , mdrp0rg(11)
#        , f_ip([13,68,3,18,20])
#        , 'RDTG'
#        , tstemt_sara_2(70)
#        , 'RTG'
        , head1(11,[66,70, 13,68,3,18,20])
#
        , dx(3,8)
        , dx(13,-8)
        , iy()
        , dh1(38,8)
        ),

    'uni0E0F':    #TO PATAK
        packline(""
        , thw1(82, 44,69,63, 49,37, (26,1),59, 83)
        , th_ko_kai(49, 53,52, 33,34)
        , srp0(26)
        , mdrprg(74)
        , f_ip([16,21,23,24,2,3,6])
        , mdrp0rg(11)
        , tstemw_sara_1(80)
        , add_ip(53,59,[56,30])
        , dx(74,8)
        , dx(21,-8)
        , ix()
        , dh1(47,14)
        , dh2(41,8)
        #y
        , sy()
        , mdap(82)
        , tvtc2(56,[50,52,53, 33,34,35,37, 27,59])
        , tstemt_2(30)
        , srp0(82)
        , tvbc(41)
        , head1(47,[60,66])
        , srp0(82)
        , tvblum(8)
        , alignrp(4)
        , alignrp(1)
#        , tstemt_sara_1(72)
#        , mdrp0rg(14)
#        , f_ip([16,11,23,24,2,6])
#        , tstemt_sara_2(76)
        , head1(14,[72,76, 16,11,23,24,2,6])
#
        , dx(6,8)
        , dx(16,-8)
        , iy()
        , dh1(44,11)
        ),

    'base.uni0E10.descless':    #THO THAN
        packline(""
        , thw0(64, 3,15, 22,48, 65)
        , srp0(3)
        , xhead1(9,61,55)
        , add_ip(3,48,[0,19])
        , add_ip(64,3,[26])
        , srp0(26)
        , tstemw_1(45)
        , srp0(65)
        , mdrpmrw(36)
        , add_ip(26,36,[29,42])
        , ix()
        , dh1(12)
        , dh2(6)
        #y
        , sy()
        , mdapr(64)
        , v_top_ro_rua(29,[26,48,46,25,23,48,12], 42, 39,32,35,36)
        , mdapr(12)
        , head2(6,[52,58])
        , srp0(64)
        , tvbc(0)
        , tstemt_1(19)
        , iy()
        , dh1(9)
        ),

    'desc.uni0E10':
        packline(""
        , thbsara(38)
        , tstemw_sara_2(26)
        , headsara2(32,[48,42])
        , mdrp0rg(21)
        , add_ip(21,26,[23,24,25,1,2,3,4])
        , headsara2(11,[58,53,16,6])
        , ix()
        #y
        , sy()
        , mdap(61)
        , mdrp0mrw(35)
        , headsara2(29,[39,45])
        , mdrp0rg(1)
        , alignrp(4)
        , alignrp(8)
        , tstemt_sara_1(26)
        , shprp2(23)
        , headsara1(14,[51,55])
        , iy()
        ),

    'uni0E11':    #THO NANGMONTHO
        packline(""
        , thw3(60, 33,27,[57,51,22], 11,10, 14,41, 1,47, 61, fround=72, dsh_extra="")
        , add_ip(33,41, [36,37,38, 17,18,19])
        , srp0(14)
        , mdrpg(8)
        , ix()
        , dh1(21)
        , dh2(27)
        #y
        , sy()
        , mdap(1)
        , alignrp(10)
        , v_head_kho_khuat(38,36,[12,14,41,8,2,47], 17,19, 18,37, 24,30,[48,54], add1=pl( alignrp(44), tstemt_2(5)))
        , iy()
        , dh2(24)
        ),

    'uni0E12':    #THO PHUTHAO
        packline(""
#        , u_x3(80, 45,'tstemw',18, 11,'tstemw',51, (53,1),'tstemw',55, 81)
, h_main_2(80, 45,tstemw_1,18, (53,1),tstemw_1,55, 81)
, ip_round(45,53,11)
, tstemw_1(51)
        , th_kho_khwai(45, 39,38,23, 29,35,[65,59,26], 11)
        , srp0(11)
        , 'SROUND 70'
        , mdrp0rg(8)
        , 'RTG'
        , head1(2,[77,71])
        , add_ip(45,51,[47,48,49,14,15,16])
        , ix()
        , dh1(32)
        , dh2(5)
        , f_dstr(27,dh_dstr)
        #y
        , sy()
        , mdap(1)
        , alignrp(38)
        , tstemt_1(23)
        , shprp2(53)
        , tvt2(55)
        , v_top_kho_khon(49,47,[45,18,12,51], 14,16, 15,48, 32,26,[56,62])
        , srp0(1)
        , tvbc(5)
        , head1(11,[68,74,52,2])
        , f_dstr(2,"15+4 16+6 ")
        , iy()
        , dh1(29,8)
        , dh2(35)
        ),

    'uni0E13':    #NO NEN
        packline(""
        , trs_no_nu(36,38, 48,42,[70,64], 74)
        , ip_front_stem(73, 24,'tstemw',12, 38)
        , xhead2(18,52,58)
        , th_ko_kai(24,28,27,8,9,s0=73)
        , ip_round(24,38,1)
        , tstemw_1(34)
        , shprp2(0)
        , add_ip(28,34,[31,5])
        , ix()
        , dh1(15)
        , dh2(21,45)
        #y  
        , sy()
        , mdap(1)
        , tstemt_1(35)
        , tvt2(38)
        , tvtc2(31,[25,27,28,8,9,10,12,2,34])
        , tstemt_2(5)
        , srp0(1)
        , tvbc(21)
        , alignrp(45)
        , head1((15,39),[(49,61),(55,67),36,48])
        , iy()
        , dh2(18,42)
        ),

    'uni0E14':    #DO DEK
        packline(""
        , thw0(54, 35,8, 1,41, 55, fround=68)
        , th_kho_khwai(35, 29,28,13, 19,25,[51,45,16], 1)
        , add_ip(35,41,[38,5])
        , ix()
        , dh1(22)
        , f_dstr(17,dh_dstr)
        #y
        , sy()
        , mdap(1)
        , alignrp(28)
        , tstemt_1(13)
        , v_top_kho_khwai(38,[35,8,2,41],5,22,16,[42,48])
        , iy()
        , dh1(19)
        , dh2(25)
        ),

    'uni0E15':    #TO TAO
        packline(""
        , thw0(54, 35,8, 1,41, 55, fround=68)
        , th_kho_khwai(35, 29,28,13, 19,25,[51,45,16], 1)
        , add_ip(35,41,[38,5])
        , ix()
        , dh1(22)
        , f_dstr(17,dh_dstr)
        #y
        , sy()
        , mdap(1)
        , alignrp(28)
        , tstemt_1(13)
        , v_top_kho_khon(39,37,[35,8,2,41], 4,6, 5,38, 22,16,[42,48])
        , iy()
        , dh1(19)
        , dh2(25)
        ),

    'uni0E16':      #THO THUNG
        packline(""
        , thw2(47, 24,12, 18,38,44, 1, 34, 48)
        , th_ko_kai(24, 28,27, 8,9, s0=47)
        , ix()
        , dh1(15)
        , dh2(21)
        #y
        , sy()
        , mdap(1)
        , tvtc2(31,[25,27,28,8,9,10,12,2,34])
        , tstemt_2(5)
        , srp0(1)
        , tvbc(21)
        , head1(15,[35,41])
        , iy()
        , dh2(18)
        ),

    'uni0E17':      #THO THAHAN
        packline(""
        , thw1(43, 16,40,34, 10,(22,9), 1,30, 44)
        , add_ip(22,2,[8])
        , mdrpg(24) 
        , ix()
        , dh1(19)
        , dh2(13)
        #y
        , sy()
        , mdap(1)
        , alignrp(9)
        , tvtc2(19,[23,24,8,2,30])
        , alignrp(27)
        , tstemt_2(5)
        , head2(13,[31,37])
        #, f_dstr(23,"14-4 15-5 16-6 ")
        , iy()
        , dh1(16)
        ),

    'uni0E18':      #THO THONG
        packline(""
        , thw0(32, 1,3, 5,31, 33, ds1="12-8 13+8 ")
        , add_ip(32,1,[9])
        , srp0(9)
        , tstemw_1(28)
        , srp0(33)
        , mdrpmrw(19)
        , add_ip(9,19,[12,25,22,15])
        , ix()
        #y
        , sy()
        , mdap(1)
        , tstemt_1(4)
        , v_top_ro_rua(12,[9,28,29,8,6,31,2], 25,22,15,18,19)
        , mdapr(2)
        , iy()
        ),

    'uni0E19':      #NO NU
        packline(""
        , trs_no_nu(15,17, 27,21,[49,43], 53)
        , ip_front_stem(52, 1,'tstemw',(14,0), 17)
        , xhead1(7,37,31)
        , ix()
        , dh1(10)
        , dh2(24,4)
        #y
        , sy()
        , mdap(0)
        , tstemt_1(14)
        , tvt2(17)
        , tvtc2(10)
        , head2(4,[28,34])
        , srp0(0)
        , tvbc(24)
        , head1(18,[40,46,15,27])
#        , f_dstr(27,"15+4 16+4 ")
        , iy()
        , dh1(7)
        , dh2(21)
        ),  

    'uni0E1A':      #BO BAIMAI
        packline(""
        , thw1(30, 7,27,21, 1,13, 15,17, 31)
        , ix()
        , dh1(10)
        , dh2(4)
        #y  
        , sy()
        , mdap(1)
        , tstemt_1(14)
        , tvt2(17)
        , tvtc2(10)
        , head2(4,[18,24])
        , iy()
        , dh1(7)
        ),

    'uni0E1B':      #PO PLA
        packline(""
        , thw1(30, 7,27,21, 1,13, 15,17, 31)
        , ix()
        , dh1(10)
        , dh2(4)
        #y  
        , sy()
        , mdap(1)
        , tstemt_1(14)
        , tvtpo(17)
        , tvtc2(10)
        , head2(4,[18,24])
        , iy()
        , dh1(7)
        ),

    'uni0E1C':      #PHO PHUNG
        packline(""
        , thw2(35, 4,16, 11,26,32, 20,22, 36)
        , add_ip(4,22,[3,2,1,18,19,2])
        , ix()
        , dh1(8)
        , dh2(14)
        #y  
        , sy()
        , mdap(1)
        , alignrp(3)
        , tvt2(22)
        , tvtc2(8,[17])
        , head2(14,[23,29])
        , add_ip(14,1,[18,2])
        , f_dstr(17,"14-4 15-5 16-6 ")
        , srp0(17)
        , alignrp(20)
        , iy()
        , dh2(11)
        ),  

    'uni0E1D':      #FO FA
        packline(""
        , thw2(35, 4,16, 11,26,32, 20,22, 36)
        , add_ip(4,22,[3,2,1,18,19,2])
        , ix()
        , dh1(8)
        , dh2(14)
        #y  
        , sy()
        , mdap(1)
        , alignrp(3)
        , tvtpo(22)
        , tvtc2(8,[17])
        , head2(14,[23,29])
        , add_ip(14,1,[18,2])
        , f_dstr(17,"14-4 15-5 16-6 ")
        , srp0(17)
        , alignrp(20)
        , iy()
        , dh2(11)
        ),  

    'uni0E1E':      #PHO PHAN
        packline(""
        , thw1(35, 10,32,26, 4,(16,3), (20,1),22, 36)
        , add_ip(16,20,[18,19,2])
        , ix()
        , dh1(13)
        , dh2(7)
        #y
        , sy()
        , mdap(1)
        , alignrp(3)
        , tvt2(22)
        , tvtc2(13,[2,17,18,19,20])
        , head2(7,[23,29])
        , iy()
        , dh1(10)
        , f_dstr(2,"14+3 15+3 16+6 ")
        ),

    'uni0E1F':      #FO FAN
        packline(""
        , thw1(35, 10,32,26, 4,(16,3), (20,1),22, 36)
        , add_ip(16,20,[18,19,2])
        , ix()
        , dh1(13)
        , dh2(7)
        #y
        , sy()
        , mdap(1)
        , alignrp(3)
        , tvtpo(22)
        , tvtc2(13,[2,17,18,19,20])
        , head2(7,[23,29])
        , iy()
        , dh1(10)
        , f_dstr(2,"14+3 15+3 16+6 ")
        ),

    'uni0E20':    #PHO SAMPHAO
        packline(""
        , thw1(47, 19,44,38, 24,12, 1,34, 48)
        , th_ko_kai(24,28,27,8,9)
        , add_ip(28,34,[31,5])
        , ix()
        , dh1(22)
        , dh2(16)
        #y
        , sy()
        , mdap(1)
        , tvtc2(31,[25,27,28, 8,9,10,12, 2,34])
        , tstemt_2(5)
        , srp0(1)
        , tvbc(16)
        , head1(22,[35,41])
        , iy()
        , dh1(19)
        ),

    'uni0E21':      #MO MA
        packline(""
        , thw1(54, (19,8),(39,51),(33,45), 13,(25,2), (27,1),29, 55, ds1="14+8 ")
        , ix()
        , dh1(22,11)
        , dh2(16,5)
        #y
        , sy()
        , mdap(1)
        , tstemt_1(27)
        , tvt2(29)
        , tvtc2(22)
        , head2(16,[30,36])
        , srp0(1)
        , tvbc(5)
        , head1(11,[42,48,26,2])
        , iy()
        , dh1(19,8)
        , f_dstr(2,"14+3 15+3 16+3 ")
        ),
    
    'uni0E22':    #YO YAK
        packline(""
        , thw2(44, (1,8),(27,19), 14,35,41, 29,31, 45, ds1="12+8 ")
        , srp0(1)
        , mdrprg(24)
        , f_ip([5])
        , ix()
        , dh1(11)
        , dh2(17)
        #y
        , sy()
        , mdap(1)
        , tstemt_1(28)
        , tvt2(31)
        , tvtc2(11)
        , head2(17,[32,38,19])
        , mdrp0mrg(23)
        , tstemt_2(24)
        , f_ip([5])
        , iy()
        , dh2(14)
        ),

    'uni0E23':    #RO RUA
        packline(""
        , thw0(54, 12,35, 8,38, 55)
        , srp0(8)
        , xhead1(3,51,45)
        , srp0(55)
        , mdrpmrw(24)
        , add_ip(12,24,[15,32,27,20])
        , ix() 
        , dh1(6)
        , dh2(0)
        #y
        , sy() 
        , mdap(54)
        , v_top_ro_rua(15,[12,35,36,11,9,38], 32, 27,20, 23,24)
        , srp0(54)
        , tvbc(0)
        , head1(6,[42,48])
        , iy()
        , dh1(3)
        ),  

    'uni0E24':      #RU
        packline(""
        , thw2(47, 24,12, 18,38,44, 1, 34, 48)
        , th_ko_kai(24, 28,27, 8,9, s0=47)
        , add_ip(28,34,[31,5])
        , ix()
        #y
        , sy()
        , mdap(47)
        , tvtc2(31,[25,27,28,8,9,10,12,2,34])
        , tstemt_2(5)
        , srp0(47)
        , tvbc(21)
        , head1(15,[35,41])
        , srp0(47)
        , tvblu(1)
        , iy()
        , dh2(18)
        ),

    'uni0E25':      #LO LING
        packline(""
        , thw2(54, 20,8, 14,45,51, (1,27),41, 55)
        , add_ip(54,20,[35])
        , add_ip(20,27,[24,5])
        , add_ip(35,41,[38,31])
        , ix()
        , dh1(11)
        , dh2(17)
        #y
        , sy()
        , mdap(1)
        , tvtc2(38,[21,8,28,41,27,24,34])
        , tstemt_2(31)
        , mdapr(34)
        , mdapr(24)
        , tstemt_2(5)
        , srp0(1)
        , tvbc(17)
        , head1(11,[42,48])
        , iy()
        , dh2(14)
        ),

    'uni0E26':    #LU
        packline(""
        , thw1(47, 19,44,38, 24,12, 1,34, 48)
        , th_ko_kai(24,28,27,8,9)
        , add_ip(28,34,[31,5])
        , ix()
        , dh1(22)
        , dh2(16)
        #y
        , sy()
        , mdap(47)
        , tvtc2(31,[25,27,28, 8,9,10,12, 2,34])
        , tstemt_2(5)
        , srp0(47)
        , tvbc(16)
        , head1(22,[35,41])
        , srp0(47)
        , tvblu(1)
        , iy()
        , dh1(19)
        ),

    'uni0E27':    #WO WAEN
        packline(""
        , thw0(38, 16,15, 8,22, 39, fstem='headstem')
        , srp0(8)
        , xhead1(3,35,29)
        , add_ip(16,22,[19,12])
        , ix()
        , dh1(6)
        , dh2(0)
        #y
        , sy()
        , mdap(38)
        , tvtc2(19,[9,22,15])
        , tstemt_2(12)
        , mdapr(15)
        , srp0(38)
        , tvbc(0)
        , head1(6,[26,32])
        , iy()
        , dh1(3)
        ),  

    'uni0E28':    #SO SALA
        packline(""
        , thw0(67, 42,14, 1,54, 68, fround=68)
        , th_kho_khwai(42, 36,35,17, 20,26,[64,58,32], 1)
        , add_ip(42,54,[45,11,47,52,9,4])
        , dx(9,8)
        , dx(52,-8)
        , ix()
        , dh1(23)
        , dh2(29)
        #y
        , sy()
        , mdap(1)
        , alignrp(35)
        , v_top_kho_khwai(45,[42,14,2,54,47,9,52,4,17], 11, 23,29,[55,61,32,20],add1=mdrpmrg(50))
        , dx(32,8)
        , dx(17,-16)
        , dx(4,8)
        , dx(47,-8)
        , iy()
        , dh2(26)
        , f_dstr_dict({47:"14-4 15-4 16-4 ", 4:"14+4 15+4 16+4 "})
        ),

    'uni0E29':      #SO RUSI
        packline(""
        , thw1(65, 7,50,44, 1,13, (15,32),(40,34), 66)
        , srp0(32)
        , mdrp0mrw(27)
        , mdrprg(21)
        , f_ip([62,56,30])
        , ix()
        , dh1(10,24)
        , dh2(4)
        #y  
        , sy()
        , mdap(1)
        , tstemt_1(14)
        , tvt2(34)
        , tvtc2(10,[24])
        , head2(4,[41,47])
        , mdapr(24)
        , mdrp0rg(18)
        , f_ip([53,59,30,32,16,40,35])
        , dx(16,8)
        , dx(35,-8)
        , iy()
        , dh1(7,21)
        ),

    'uni0E2A':      #SO SUA
        packline(""
        , thw2(66, 20,8, 14,57,63, (1,27),53, 67)
        , add_ip(66,20,[41])
        , add_ip(20,27,[24,5])
        , add_ip(41,53,[44,37,46,51,35,30])
        , dx(35,8)
        , dx(51,-8)
        , ix()
        , dh1(11)
        , dh2(17)
        #y
        , sy()
        , mdap(1)
        , tvtc2(44,[21,8,28,53,8,24,40,27])
        , mdrpmrg(49)
        , tstemt_2(37)
        , mdapr(40)
        , mdapr(24)
        , tstemt_2(5)
        , srp0(1)
        , tvbc(17)
        , head1(11,[54,60])
        , dx(30,8)
        , dx(46,-8)
        , iy()
        , dh2(14)
        , f_dstr_dict({46:"14-4 15-4 16-4 ", 30:"14+4 15+4 16+4 "})
        ),

    'uni0E2B':      #HO HIP
        packline(""
        , thw1(61, 14,46,40, 8,(20,7), 1,36, 62)
        , add_ip(20,2,[6])
        , srp0(6)
        , mdrpg(22) 
        , srp0(36)
        , mdrp0rg(32)
        , 'SROUND 70'
        , mdapr(32,"14+8 ")
        , 'RTG'
        , head2(26,[58,52,24,34,4])
        , ix()
        , dh1(17,29)
        , dh2(11)
        #y
        , sy()
        , mdap(1)
        , alignrp(7)
        , tvtc2(17,[21,22,6,2,36])
        , alignrp(29)
        , head2(11,[(37,49),(43,55)])
        , srp0(49)
        , tstemt_2(4)
        , f_ip([24,34])
        , f_dstr(21,"14-4 15-5 16-6 ")
        , iy()
        , dh1(14,26)
        , dh2(32)
        ),

    'uni0E2C':      #LO CHULA
        packline(""
        , thw1(64, 10,49,43, 4,(16,3), (20,1),39, 65)
        , srp0(20)
        , xhead1(26,61,55)
        , add_ip(16,20,[18,19,2])
        , ix()
        , dh1(13,29)
        , dh2(7,23)
        #y
        , sy()
        , mdap(1)
        , alignrp(3)
        , tvtc2(13,[2,17,18,19,20])
        , head2(7,[40,46])
        , srp0(1)
        , mirp0rg("ecvheight_shoot",29)
        , head2(23,[52,58,39,32])
        , iy()
        , dh1(10,26)
        , f_dstr(2,"14+3 15+3 16+6 ")
        ),

    'uni0E2D':      #O ANG
        packline(""
        , thw2(42, 1,13, 8,33,39, 15,29, 43, ds1="12+8 ")
        , add_ip(42,1,[23])
        , add_ip(23,29,[26,19])
        , ix()
        , dh1(5)
        , dh2(11)
        #y
        , sy()
        , mdap(1)
        , tstemt_1(14)
        , tvtc2(26,[22,16,29,5])
        , tstemt_2(19)
        , mdapr(22)
#        , mdrp0mrw(5)
, mdapr(5)
        , head2(11,[30,36])
        , iy()
        , dh2(8)
        ),  

    'uni0E2E':      #HO NOKHUK
        packline(""
        , thw2(58, (1,23),(13,43), 8,49,55, 15,35, 59, ds1="12+8 ")
        , add_ip(23,35,[26,40,36,20, 38,33,28])
        , dx(38,24)
        , dx(33,-16)
        , ix()
        , dh1(5)
        , dh2(11)
        #y
        , sy()
        , mdap(1)
        , tstemt_1(14)
        , tvtc2(26,[16,35,5])
        , tstemt_2(40)
#        , mdrp0rg(20)
#        , f_ip([28,38,33,18])
#        , tstemt_sara_1(36)
#        , mdrp0mrw(5)
, mdrp0rg(36)
, tstemt_sara_2(20)
, mdapr(5)
        , head2(11,[46,52])
        , iy()
        , dh2(8)
        ),

    'uni0E2F':      #PAIYAN NOI
        packline(""
        , thw0(36, 8,17, (1,22),23, 37, fstem='hsph')
        , head1(14,[33,27,17])
        , ix()  
        , dh1(11)
        #y  
        , sy()
        , mdap(1)
        , tvt2(23)
        , tvtc2(11,[2])
        , head2(17,[24,30])
        , mdrp0rg(19)
        , tstemt_2(5)
        , iy()
        , dh2(14)
        ),  

    'uni0E30':      #SARA A
        packline(""
        , srp0(60)
        , 'SROUND 70'
        , mdrp0rw(3)
        , 'RTG'
        , alignrp(33)
        , head1((9,39),[(27,57),(21,51)])
        , mdapr(61)
        , mdrp0mrg(15)
        , alignrp(45)
        , ix()
        , dh1(36,6)
        #y  
        , sy()
        , mdapr(0)
        , tstemt_1(11)
        , xhead2(6,24,18)
        , mdrprg(14)
        #
        , mdapr(30,"11+8 ")
        , tstemt_1(41)
        , xhead2(36,54,48)
        , mdrprg(44)
        , iy()
        , dh1(3,33)
        , dh2(39,9)
        ),

    'uni0E31':      #MAI HAN-AKAT
        packline(""
        , mdapr(3)
        , mdrprg(15)
        , head1(9,[27,21])
        , ix()
        , dh1(6)
        #y  
        , sy()
        , tvtsara(0)
        , tstemt_1(11)
        , xhead2(6,24,18)
        , mdrprg(14)
        , iy()
        , dh1(3)
        , dh2(9)
        ),

    'uni0E32':    #SARA AA
        packline(""
        , thw0(16, 9,8, 1,15, 17, fstem='headstem')
        , add_ip(9,15,[12,5])
        , ix()
        #y
        , sy()
        , mdap(1)
        , tvtc2(12,[8,2,15])
        , tstemt_2(5)
        , mdapr(8)
        , iy()
        ),  

    'uni0E34':    #SARA I
        packline(""
        , thbsara(0)
        , tstemw_2(9)
        , mdrp0rg(3)
        , tstemw_1(15)
        , ix()
        #y
        , sy()
        , tvtsara(0)
        , mirp0rg("tstemw",15)
        , f_ip([3,9])
        , mdrp0rw(12)
        , tstemw_sara_1(6)
        , iy()
        ),
    
    'uni0E35':    #SARA II
        packline(""
        , thbsara(0)
        , tstemw_2(12)
        , tstemtc_2(10)
        , mdrp0rg(3)
        , tstemw_1(18)
        , ix()
        #y
        , sy()
        , tvtsara(0)
        , mirp0rg("tstemw",18)
        , f_ip([3,12])
        , mdrp0rw(15)
        , tstemw_sara0_1(6)
        , mdrpmrg(11)
        , mdapr(11)
        , iy()
        ),
    
    'uni0E36':    #SARA UE
        packline(""
        , thbsara(0)
        , tstemw_2(19)
        , mdrp0mrg(14)
        , headsara2(8,[37,31])
        , srp0(0)
        , mdrp0rg(3)
        , tstemw_1(25)
        , ix()
        #y
        , sy()
        , tvtsara(0)
        , mirp0rg("tstemw",25)
        , f_ip([3,19])
        , mdrp0mrg(22)
        , tstemw_sara0_1(6)
        , mdrp0rw(11)
        , mdapr(11)
        , headsara2(17,[28,34])
        , iy()
        ),

    'uni0E37':    #SARA UUE
        packline(""
        , thbsara(0)
        , tstemw_2(16)
        , tstemt0_2(14)
        , mdrp0mrg(11)
        , mdapr(11)
        , tstemt_2(9)
        , srp0(0)
        , mdrp0rg(3)
        , tstemw_1(22)
        , ix()
        #y  
        , sy()   
        , tvtsara(0)
        , mirp0rg("tstemw",22)
        , f_ip([3,16])
        , mdrp0rw(19)
        , f_ip([11,13])
        , tstemw_sara0_1(6)
        , mdrpmrg(10)
        , mdapr(10)
        , shprp2(15)
        , iy()
        ),  

    'uni0E38':    #SARA U
        packline(""
        , thbsara(13)
        , tstemw_sara_2(1)
        , mdrpmrg(7)
        , f_ip([23,17])
        , ix()
        #y  
        , sy()
        , mdap(26) 
        , mdrp0mrw(10)
        , head_sara0_2(4)
        , f_ip([14,20])
        , mdrpmrg(1)
        , iy()
        ),  

    'uni0E39':    #SARA UU
        packline(""
        , thbsara(17)
        , tstemw_sara0_2(15)
        , mdrp0mrw(13)
        , mdapr(13)
        , tstemw_sara_2(1)
        , mdrpmrg(7)
        , f_ip([27,21])
        , ix() 
        #y  
        , sy()
        , mdap(30)
        , mdrp0mrw(10)
        , mdrprg(17)
        , mdrp0rg(4)
        , alignrp(14)
        , f_ip([24,18])
        , tstemt_sara_2(1)
        , iy()
        ),

    'uni0E3A':    #PHINTHU
        packline(""
        , thbsara(9)
        , mdrpmrg(3)
        , ix() 
        #y  
        , sy()
        , mdap(12)
        , mdrp0mrw(6)
        , mdrpmrg(0)
        , iy() 
        ),

    'uni0E3F':    #THAI CURRENCY SYMBOL BAHT
        packline(""
        , thw0(49, 3,(26,39), 30,18, 50, fround=70, fstem='ecstemt', rstem='ecstemtc')
        , srp0(30)
        , mdrp0g(43)
        , ecstemtc_1(12)
        , ip_middle_stem(26, (23,1,36,5),'headstem',(34,22,47,7), 43)
        , ix()
        #y  
        , sy()
        , mdapr(2)
        , alignrp(22)
        , mdrpmrg(1)
        , tstemw_sara_1(23)
        , shprp2(35)
        , mdapr(5)
        , alignrp(8)
        , mdrpmrg(6)
        , tstemw_sara_2(37)
        , shprp2(47)
        , ip_middle_stem(5, (36,48),'tstemw_sara',(24,34), 23)
        , f_ip([15])
        , iy()
        ),

    'uni0E40':    #SARA E
        packline(""
#        , u_x1f(26, 3,'tstemw',5, 11, 27)
, h_main_1(26, 3,tstemw_1,5, 27)
, srp0(3)
        , xhead2(11,17,23)
        , ix()
        , dh1(8)
        , dh2(0)
        #y  
        , sy()
        , mdap(26)
        , tvt2(5)
        , tvbc(0)
        , head1(8,[14,20])
        , iy()
        , dh2(11)
        ),

    'uni0E42':    #SARA O
        packline(""
#        , u_x1f(54, 3,'tstemw',33, 39, 55)
, h_main_1(54, 3,tstemw_1,33, 55)
, srp0(3)
        , xhead2(39,45,51)
        , ip_round(54,3,7)
        , tstemw_1(30)
        , mdrprg(19)
        , f_ip([10,27,15,22])
        , ix()
        , dh1(36)
        , dh2(0)
        #y  
        , sy()
        , mdap(54)
        , tvbc(0)
        , head1(36,[42,48])
        #
        , mdap(10)
        , tstemt_2(27)
        , 'RTDG'
        , mdrp0rg(22)
        , 'RTG'
        , tstemt_1(15)
        , srp0(10)
        , mdrp0rg(18)
        , tstemt_2(19)
        , add_ip(10,0,[7,30,6,31,4,33])
        , iy()   
        , dh2(39)
        ),

    'uni0E43':    #SARA AI MAI MUAN
        packline(""
#        , u_x1f(67, 3,'tstemw',34, 40, 68)
, h_main_1(67, 3,tstemw_1,34, 68)
, srp0(3)
        , xhead2(40,46,52)
        , mdrp0rg(9)
        , tstemw_1(29)
        , mdrp0mrw(17)
        , 'SROUND 70'
        , mdrpmrb(58)
        , 'RTG'
        , mdrp0rg(23)
        , 'SROUND 70'
        , mdrpmrb(64)
        , 'RTG'
        , ix()
        , dh1(37)
        , dh2(20,0)
        #y  
        , sy()
        , mdap(67)
        , tvbc(0) 
        , head1(37,[43,49])
        #
        , mdap(26)
        , tstemt0_2(12)
        , mdrp0rg(14,"11+8 12+8 13+8 14+8 15+8 16+8 ")
        , 'SROUND 70'
        , mdrpmrb(61)
        , 'RTG'
        , mdrp0rg(20,"11-8 15-8 16-8 ")
        , 'SROUND 70'
        , mdrpmrb(55)
        , 'RTG'
        , iy()
        , dh2(17,40)
        ),

    'uni0E44':    #SARA AI MAIMALAI
        packline(""
#        , u_x1f(48, 3,'tstemw',27, 33, 49)
, h_main_1(48, 3,tstemw_1,27, 49)
, srp0(3)
        , xhead2(33,39,45)
        , srp0(3)
        , mdrprg(15)
        , f_ip([16,19,12,21,9,24,7])
        , ix()
        , dh1(30)
        , dh2(0)
        #y  
        , sy()
        , mdap(48)
        , tvbc(0)
        , head1(30,[36,42])
        #
        , mdap(24)
        , tstemtc_2(7)
        , mdrprg(16)
        , mdrp0rg(12)
        , tstemt_1(19)
        , iy()
        , dh2(33)
        ),

    'uni0E45':    #LAKKHANGYAO
        packline(""
#        , u_x1(16, 1,'tstemw',15, 17)
, h_main_1(16, 1,tstemw_1,15, 17)
, srp0(1)
        , mdrp0rg(9)
        , mirpmb('headstem',8)
        , add_ip(9,15,[12,5])
        , ix()
        #y
        , sy()
        , mdap(16)
        , tvtc2(12,[8,2,15])
        , tstemt_2(5)
        , mdapr(8)
        , srp0(16)
        , tvblu(1)
        , iy()
        ),

    'uni0E46':    #MAIYAMOK
        packline(""
        , thw0(38, 19,8, 1,25, 39, fstem='tstemt')
        , head1(13,[35,29])
        , add_ip(19,25,[21,22,23,4,5,6])
        , ix()
        , dh1(10)
        , dh2(16)
        #y
        , sy()
        , mdap(38)
        , tvtc2(21,[2,25])
        , alignrp(23)
        , tstemt_2(6)
        , shprp2(4)
        , 'RUTG'
        , mdrp0rg(5)
        , 'RTG'
        , tstemt_1(22)
        , mdrp0rg(10)
        , mdapr(10)
        , head2(16,[26,32])
        #
        , srp0(38)
        , tvblu(1)
        , iy()
        , dh2(13)
        ),

    'uni0E47':    #MAITAIKHU
        packline(""
        , mdap(41)
        , mdrprg(17)
        , mdrprg(35,"10-8 16+8 ")
        , f_ip([53,47])
        , mdrp0rg(10)
        , f_ip([26,29,5,3])
        , tstemw_sara_1(23)
        , ix()
        #y
        , sy()
        , tvtsara(0)
        , alignrp(7)
        , tstemt_sara_1(26)
        , mdrprg(38,"9-4 10-4 15-8 16-8 20-8 21-8 ")
        , f_ip([44,50,32,3,29])
        , mdrp0mrg(20)
        , tstemt_sara0_1(13)
        , mdrpmrg(16)
        , iy()
        ),

    'base.uni0E47.high':    #MAITAIKHU
        packline(""
        , mdap(44)
        , mdrprg(19)
        , mdrprg(38)
        , f_ip([56,50])
        , mdrp0rg(12)
        , f_ip([25,28,31,9,5])
        , ix()
        #y
        , sy()
        , tvtwanayuk(0)
        , alignrp(9)
        , mdrprg(41)
        , f_ip([47,53,31,5,28,36])
        , mdrprg(16)
        , f_ip([21])
        , iy()
        ),

    'uni0E48':    #MAI EK
        packline(""
        , mdap(0)
        , tstemt_2(1)
        , ix()
        #y
        , sy()
        , tvtwanayuk(0)
        , mdrpmg(3)
        , iy()
        ),

    'base.uni0E48.low':    #MAI EK
        packline(""
        , thbsara(0)
        , tstemw_sara_2(1)
        , ix()
        #y
        , sy()
        , tvtsara(0)
        , mdrpmg(3)
        , iy()
        ),

    'uni0E49':    #MAI THO
        packline(""
        , mdap(15)
        , mdrprg(22)
        , mdrprg(2)
        , f_ip([9,34,28,6,18])
        , ix()
        #y
        , sy()
        , tvtwanayuk(0)
        , mdrp0rg(6)
        , f_ip([3,18])
        , mdrp0rg(12)
        , f_ip([31,25,21])
        , iy()
        ),

    'base.uni0E49.low':    #MAI THO
        packline(""
        , mdap(15)
        , mdrprg(22)
        , headsara2(9,[34,28,6,18])
        , mdrprg(2)
        , ix()
        , dh1(12)
        , f_dstr_dict({19:"15+5 16+5 ", 7:"15+6 16+6 "}) 
        #y
        , sy()
        , tvtsara(0)
        , tstemt_sara_1(3)
        , shprp2(18)
        , mdrp0rg(6)
        , mdrprg(21)
        , headsara1(12,[25,31])
        , iy()
        , dh1(9)
        , dh2(15)
        ),

    'uni0E4A':    #MAI TRI
        packline(""
        , mdap(29)
        , tstemt_sara_2(4)
        , mdrprg(37)
        , mdrp0rg(21)
        , f_ip([24,25,26,6,7,8])
        , tstemt_sara_2(10)
        , mdrprg(15,"12-8 18-8 ")
        , f_ip([50,44])
        , ix()
        #y
        , sy()
        , tvtwanayuk(1)
        , alignrp(18)
        , tstemt_sara_1(2)
        , shprp2(32)
        , mdrprg(12,"11-8 12-8 13-8 14-8 16-8 ")
        , f_ip([41,47])
        , mdrp0rg(24)
        , alignrp(26)
        , mdrprg(36)
        , tstemt_sara_2(8)
        , shprp2(6)
        , iy()
        , dx(25,-16)
        ),

    'base.uni0E4A.low':    #MAI TRI
        packline(""
        , mdap(29)
        , tstemw_sara_2(4)
        , mdrprg(37)
        , mdrp0rg(21)
        , f_ip([24,25,26,6,7,8])
        , tstemw_sara_2(10)
        , mdrprg(15,"15-8 16-8 ")
        , f_ip([50,44])
        , ix()
        , dh1(12)
        , dh2(18)
        #y
        , sy()
        , tvtsara(1)
        , alignrp(18)
        , tstemt_sara_1(2)
        , shprp2(32)
        , mdrprg(12,"11-8 12-8 13-8 14-8 16-8 ")
        , f_ip([41,47])
        , mdrp0rg(24)
        , alignrp(26)
        , mdrprg(36)
        , tstemt_sara_2(8)
        , shprp2(6)
        , iy()
        , dh1(21)
        , dh2(15)
        , dx(25,-16)
        ),

    'uni0E4B':    #MAI CHATTAWA
        packline(""
        , mdap(10)
        , mdrp0rg(11)
        , alignrp(7)
        , tstemt_sara0_2(1)
        , alignrp(5)
        , mdrprg(3)
        , ix()
        #y  
        , sy()
        , tvtwanayuk(0)
        , mdrp0rg(11)
        , alignrp(2)
        , tstemt_sara0_1(8)
        , alignrp(5)
        , mdrprg(7)
        , iy()
        ),

    'base.uni0E4B.low':    #MAI CHATTAWA
        packline(""
        , thbsara(10)
        , mdrp0rg(11)
        , alignrp(7)
        , tstemw_sara0_2(1)
        , alignrp(5)
        , mdrprg(3)
        , ix()
        #y  
        , sy()
        , tvtsara(0)
        , mdrp0rg(11)
        , alignrp(2)
        , tstemw_sara0_1(8)
        , alignrp(5)
        , mdrprg(7)
        , iy()
        ),

    'uni0E4C':    #THANTHAKAT
        packline(""
        , mdap(17)
        , mdrprg(11)
        , mdrprg(3)
        , f_ip([29,23])
        , ix()
        #y  
        , sy()
        , tvtwanayuk(0)
        , mdrp0rg(6)
        , f_ip([20,26])
        , mdrpmrg(10)
        , tstemt_sara_2(14)
        , iy()
        ),

    'base.uni0E4C.low':    #THANTHAKAT
        packline(""
        , mdap(14)
        , mdrprg(10)
        , headsara2(3,[26,20])
        , ix()
        #y  
        , sy()
        , tvtsara(0)
        , headsara1(6,[17,23])
        , mdrpmrg(9)
        , tstemt_sara_2(12)
        , iy()
        ),

    'uni0E4D':    #NIKHAHIT
        packline(""
        , mdap(9)
        , head2(3,[21,15])
        , ix()
        #y
        , sy()
        , tvtsara(0)
        , head1(6,[12,18])
        , iy()
        ),

    'base.uni0E4D.high':    #NIKHAHIT
        packline(""
        , mdap(9)
        , mdrprg(8)
        , f_ip([21,15])
        , ix()
        #y
        , sy()
        , tvtwanayuk(0)
        , mdrprg(6)
        , f_ip([12,18])
        , iy()
        ),

    'uni0E4E':    #YAMAKKAN
        packline(""
        , thbsara(15)
        , mdrp0rg(10)
        , f_ip([25,34,7])
        , tstemw_sara_1(21)
        , mdrp0rg(4)
        , tstemw_sara_1(30)
        , ix()
        #
        , sy()
        , tvtsara(0)
        , tstemt_sara_1(33)
        , mdrp0rg(13)
        , f_ip([24])
        , tstemt_sara_2(18)
        , mdapr(24)
        , tstemt_sara_2(27)
        , f_ip([7])
        , iy()
        ),

    'uni0E4F':    #FONGMAN
        packline(""
        , mdapr(37) 
        , mdrp0mrw(9)
        , tstemw0_2(15)
        , mdrpmrw(33)
        , srp0(9)
        , mdrp0rg(3)
        , tstemw0_1(21)
        , mdrpmrw(27)
#        , add_ip(27,33,[45,39])
        , ix()
        #y  
        , sy()
        , mdapr(0) 
        , tstemw0_1(12)
        , mdrpmrw(24)
        , srp0(0)
        , mdrp0rg(6)
        , tstemw0_2(18)
        , mdrpmrw(30)
#        , add_ip(30,24,[36,42])
        , iy()
        ),

    'uni0E50':    #THAI DIGIT ZERO
        packline(""
        , thw0(24, 3,21, 15,9, 25)
        , ix()
        #y  
        , sy()
        , mdap(24)
        , tvtnc(6)
        , tstemt_2(18)
        , srp0(24)
        , tvbc(0)
        , tstemt_1(12)
        , iy()
        ),

    'uni0E51':    #THAI DIGIT ONE
        packline(""
        , thw0(48, 3,22, 16,9, 49)
        , ip_round(3,16,27)
        , mdapr(27)
        , mdrpmrg(13)
        , head1(33,[45,39])
        , ix()
        , dh1(30)
        #y  
        , sy()
        , mdapr(13)
        , tstemtc_2(12)
        , tvtnc(6,[0,3,22,16,9])
        , tstemtc_2(19)
        , mdapr(0)
        , tstemtc_1(25)
        , mdrp0rg(30)
        , xhead0(42,36,direction='-')
        , iy()
        , dh1(27)
        , dh2(33)
        ),

    'uni0E52':    #THAI DIGIT TWO
        packline(""
        , thw0(54, 4,12, 17,41, 55)
        , ip_round(4,17,35)
        , tstemw_1(24)
        , head1(29,[51,45])
        , add_ip(35,41,[37,38,39,20,21,22])
        , ix()
        , dh1(26)
        , dh2(32)
        #y  
        , sy()
        , mdap(0)
        , tstemt_1(16)
        , tvtnc(39)
        , alignrp(37)
        , mdrpmrg(9)
        , tstemt_2(20)
        , shprp2(22)
        , 'RUTG' , mdrp0mrg(21), 'RTG'
        , mdrpb(38)
        , srp0(39)
        , mdrp0rg(26)
        , mdapr(26)
        , head2(32,[42,48])
        , iy()
        , dh2(29)
        ),

    'uni0E53':    #THAI DIGIT THREE
        packline(""
        , thw0(60, 33,17, 4,45, 61)
        , xhead2(24,51,57)
        , ip_round(33,4,11)
        , tstemw_1(10)
        , f_ip([39])
        , ix()
        , dh1(21)
        , dh2(27)
        #y  
        , sy()
        , mdap(1)
        , tvtnc(42,[33,17,11,39,4,45])
        , alignrp(36)
        , tstemt_2(7)
        , shprp2(14)
#        , mdapr(11)
        , srp0(1)
        , tvbc(27)
        , head1(21,[48,54])
        , iy()
        , dh2(24)
        ),

    'uni0E54':    #THAI DIGIT FOUR
        packline(""
#        , u_x1f(57, 10,'tstemw',25, 44, 58)
, h_main_10(57, 10,tstemw_1,25, 44, 58)
        , ip_round(10,44,32)
        , head1(38,[54,48,30,41])
        , srp0(44)
        , mdrprg(18)
        , ix()
        , dh1(35)
        #y  
        , sy()
        , mdap(0)
        , tstemt_1(44)
        , tvtn(14,[10,25])
        , mdrprg(17)
        , tstemt_2(21)
        , srp0(0)
        , mdrp0rg(35,"18-8 ")
        , f_ip([30,41])
        , xhead0(51,45,direction='-')
        , srp0(0)
        , tvbc(7)
        , tstemtc_1(28)
        , iy()
        , dh1(32)
        , dh2(38)
        ),

    'uni0E55':    #THAI DIGIT FIVE
        packline(""
#        , u_x1f(78, 10,'tstemw',34, 53, 79)
, h_main_10(78, 10,tstemw_1,34, 53, 79)
        , ip_round(10,53,41)
        , head1(47,[63,57,39,50])
        , srp0(53)
        , mdrprg(27)
        , srp0(41)
        , mdrp0rg(15)
        , head1(21,[75,69,13,23])
        , ix()
        , dh1(44,18)
        #y  
        , sy()
        , mdap(0)
        , tstemt_1(53)
        , tvtn(23,[10,34])
        , alignrp(13)
        , mdrprg(26)
        , tstemt_2(30)
        , mdrp0rg(18,"18-8 ")
        , xhead0(72,66,direction='-')
        , srp0(0)
        , mdrp0rg(44,"18-8 ")
        , f_ip([39,50])
        , xhead0(60,54,direction='-')
        , srp0(0)
        , tvbc(7)  
        , tstemtc_1(37)
        , iy()
        , dh1(47,21)
        , dh2(41,15)
        ),

    'uni0E56':    #THAI DIGIT SIX
        packline(""
        , thw0(55, 27,34, 20,40, 56, fstem='tstemt_sara')
        , mdrprg(30)
        , mdrp0rg(6)
        , head1(12,[52,46])
        , ix()
        , dh1(9)
        #y  
        , sy()
        , mdap(55)
        , tvtnc(37,[20,40]) 
        , tstemt_2(23)
        , mdrp0rg(31)
        , mdrpg(30)
        , srp0(55)
        , tvbc(0)
        , tstemt_1(17)
        , mdrp0rg(3)
        , head1(9,[43,49])
        , iy()
        , dh1(6)
        , dh2(12)
        ),

    'uni0E57':    #THAI DIGIT SEVEN
        packline(""
        , thw0(70, 34,17, 52,54, 71)
        , ip_middle_stem(34, 4,'tstemw',46, 52)
        , ip_middle_stem(34, 11,'tstemw',10, 4)
        , f_ip([40])
        , srp0(34)
        , xhead2(25,61,67)
        , add_ip(17,11,[37,14])
        , add_ip(10,4,[43,7])
        , ix()
        , dh1(22)
        , dh2(28)
        #y  
        , sy()
        , mdap(1)
        , tstemt_1(49)
        , f_ip([2])
        , tvtnc(43,[34,17,40,4,46,11])
        , alignrp(37)
        , mdrprg(54)
        , tstemt_2(7)
        , shprp2(14)
        , srp0(1)
        , tvbc(28)
        , head1(22,[58,64])
        , iy()
        , dh2(25)
        ),

    'uni0E58':    #THAI DIGIT EIGHT
        packline(""
#        , u_x1f(62, 4,'tstemw',19, 40, 63)
, h_main_10(62, 4,tstemw_1,19, 40, 63)
        , srp0(40)
        , head2(34,[59,53,31])
        , ip_round(19,34,0)
        , tstemt_sara_2(22)
        , add_ip(0,40,[24,48,29,43])
        , srp0(40)
        , mdrprg(12)
        , ix()  
        , dh1(37)
        #y  
        , sy()
        , mdap(1)
        , tstemt_1(22)
        , tvtn(8,[4,19])
        , mdrprg(11)
        , tstemt_2(15)
        , srp0(1)
        , mdrp0rg(37)
        , head2(31,[50,56])
        , srp0(1)
        , tvbc(43)
        , tstemt_1(29)
        , mdrp0rg(24)
        , tstemt_2(48)
        , iy()
        , dh1(34)
        ),

    'uni0E59':    #THAI DIGIT NINE
        packline(""
        , thw0(64, 25,8, 1,0, 65)
        , xhead2(16,55,61)
        , add_ip(25,1,[2])
        , srp0(2)
        , tstemw_1(51)
        , f_ip([31])
        , add_ip(8,2,[28,5])
        , srp0(1)
        , mdrp0rg(40)
        , f_ip([34,4,37,44])
        , mdrpg(41)
        , ix()  
        , dh1(13)
        , dh2(19)
        #y  
        , sy()
        , mdap(1)
        , tvtnc(34,[25,8,2,51,31])
        , alignrp(28)
        , mdrprg(40)
        , tstemt_2(47)
        , shprp2(5)
        , mdrp0rg(44)
        , tstemt_1(37)
        , srp0(1)
        , tvbc(19)
        , head1(13,[52,58])
        , iy()
        , dh1(16)
        ),

    'uni0E5A':      #ANGKHANKHU
        packline(""
        , thw0(40, 8,17, 37,39, 41, fstem='ecstemwc')
        , head1(14,[33,27])
        , ip_middle_stem(8, (1,22),'tstemw',23, 37)
        , ix()
        , dh1(11)
        #y  
        , sy()
        , mdap(1)
        , alignrp(37)
        , tvt2(23)
        , shprp2(39)
        , tvtc2(11,[2])
        , head2(17,[24,30])
        , mdrp0rg(19)
        , tstemt_2(5)
        , iy()
        , dh2(14)
        ),

    'uni0E5B':      #KHOMUT
        packline(""
#        , u_x1f(86, 3,'tstemw',27, 55, 87)
, h_main_10(86, 3,tstemw_1,27, 55, 87)
        , mdrp0rg(15)
        , xhead0(83,77)
        , mdrp0rg(9)
        , tstemtc_2(21)
        , add_ip(9,87,[33,71,39,65,45,59])
        , ix()
        , dh1(18)
        , dh2(12)
        #y  
        , sy()
        , mdapr(6)
        , tstemt_2(24)
        , mdapr(86)
        , tvbc(0)
        , tstemt0_1(30)
        , mdrp0mrw(12) 
        , mdapr(12)
        , head1(18,[74,80])
        , add_ip(24,30,[36,39,42,45,48, 71,68,65,62,59])
        , mdapr(53)
        , tstemt_2(56)
        , iy()
        , dh1(15)
        ),

    }



#++++++++++++++++++++++++++++++

#----- MODIFY pseudo_code_dict BY -----------
#----- SUBSTITUTE FUNCTION IN TEXT FORM -----
#----- TO REAL pseudo_code ------------------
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
                p_list[j] = p_list[j].rep_listace(t, eval(t))
    pseudo_code_dict[i] = '\n'.join(p_list)
