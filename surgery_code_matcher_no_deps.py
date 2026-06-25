#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
手术收费代码智能匹配系统 - 无依赖纯Python版
无需安装pandas，打包更稳定
"""

import tkinter as tk
from tkinter import ttk, messagebox
import json
import os
import sys

# ============================================
# 配置
# ============================================
JSON_PATH = "surgery_data.json"

# ============================================
# 医学知识库（同前）
# ============================================
BODY_PART_SYNONYMS = {
    "桡骨远端": ["桡骨下端", "distal radius", "桡骨远段", "colles", "smith", "barton", "科雷氏", "史密斯", "巴顿"],
    "桡骨": ["radius", "桡骨茎突", "桡骨头", "桡骨干", "桡骨远端", "桡骨近端"],
    "尺骨": ["ulna", "尺骨干", "尺骨鹰嘴", "尺骨茎突", "尺骨远端", "尺骨近端"],
    "尺桡骨": ["桡尺骨", "前臂双骨", "前臂骨折"],
    "肱骨": ["humerus", "肱骨干", "肱骨近端", "肱骨远端", "肱骨髁", "肱骨头", "肱骨大结节"],
    "锁骨": ["clavicle", "锁骨骨折"],
    "肩胛骨": ["scapula", "肩胛盂", "肩峰"],
    "腕关节": ["wrist", "手腕", "腕部", "腕骨", "桡腕关节"],
    "掌骨": ["metacarpal", "掌骨骨折"],
    "指骨": ["phalanx", "手指骨折", "指骨骨折", "末节指骨", "中节指骨"],
    "手部": ["hand", "手掌", "手指"],
    "股骨": ["femur", "股骨干", "股骨颈", "股骨转子", "股骨头", "股骨髁"],
    "胫骨": ["tibia", "胫骨干", "胫骨平台", "胫骨近端", "胫骨远端"],
    "腓骨": ["fibula", "腓骨干"],
    "胫腓骨": ["胫腓骨", "小腿双骨", "小腿骨折"],
    "髌骨": ["patella", "膝盖骨"],
    "踝关节": ["ankle", "踝部", "踝骨", "距骨", "跟骨", "舟骨", "骰骨", "楔骨"],
    "足部": ["foot", "足骨", "跖骨", "趾骨"],
    "髋关节": ["hip", "髋臼", "股骨头"],
    "膝关节": ["knee", "膝部", "髌股关节"],
    "颈椎": ["cervical", "颈部", "寰枢椎", "颈段"],
    "胸椎": ["thoracic", "胸段"],
    "腰椎": ["lumbar", "腰部", "腰段"],
    "脊柱": ["spine", "脊椎", "椎体", "椎管"],
    "骶骨": ["sacrum", "骶髂"],
    "骨盆": ["pelvis", "髋臼", "耻骨", "坐骨", "髂骨"],
    "正中神经": ["median nerve", "正中N"],
    "尺神经": ["ulnar nerve", "尺N"],
    "桡神经": ["radial nerve", "桡N"],
    "臂丛": ["brachial plexus"],
    "坐骨神经": ["sciatic nerve"],
    "关节": ["joint", "关节腔", "关节面"],
    "骨折": ["fracture", "断裂", "粉碎性", "开放性", "闭合性", "骨不连", "畸形愈合"],
    "脱位": ["dislocation", "错位"],
}

PROCEDURE_SYNONYMS = {
    "切开复位内固定": ["ORIF", "切开复位", "内固定", "钢板", "螺钉", "髓内钉", "克氏针", "钢丝", "螺丝钉"],
    "闭合复位内固定": ["闭合复位", "微创复位", "经皮复位"],
    "外固定": ["外固定架", "外支架", "Ilizarov", "环形支架"],
    "关节置换": ["人工关节", "假体", "全髋", "全膝", "半髋", "表面置换"],
    "关节镜": ["关节镜下", "镜下", "arthroscopy", "微创关节"],
    "融合": ["植骨融合", "关节融合", "脊柱融合", "内固定融合"],
    "减压": ["椎管减压", "神经减压", "脊髓减压", "椎板切除", "椎板成形"],
    "松解": ["粘连松解", "神经松解", "肌腱松解", "关节松解"],
    "重建": ["韧带重建", "功能重建", "结构重建"],
    "移植": ["植骨", "骨移植", "皮瓣移植", "肌腱移植", "神经移植"],
    "切除": ["病灶切除", "肿瘤切除", "肿物切除", "清创"],
    "探查": ["神经探查", "血管探查", "手术探查"],
    "截肢": ["截指", "截趾", "断肢", "残端修整"],
    "再植": ["断指再植", "断肢再植", "断掌再植"],
}

PDF_MAPPINGS = {
    "骨伤制动外固定费（小）": ["各部位多头带包扎术", "手法牵引复位术", "石膏固定术（小）", "石膏固定术（小）（前臂石膏托）", "石膏固定术（小）（管型及小腿U型石膏）", "石膏托固定术(小)", "管型石膏固定术(小)", "伊氏架拆除石膏固定术", "人工关节脱位复位术"],
    "骨伤制动外固定费（中）": ["各部位多头带包扎术", "手法牵引复位术", "石膏固定术（中）", "石膏固定术（中）（石膏托）", "石膏固定术（中）（上肢管型石膏）", "尺骨骨骺损伤闭合性复位术", "桡骨骨骺损伤闭合复位术", "颈椎脱位闭合复位术", "石膏托固定术(中)", "管型石膏固定术(中)", "伊氏架拆除石膏固定术", "包扎固定术", "先天性马蹄内翻足石膏固定矫形术", "人工关节脱位复位术", "髋关节脱位切开复位石膏固定术"],
    "骨伤制动外固定费（大）": ["各部位多头带包扎术", "手法牵引复位术", "石膏固定术（大）", "石膏固定术（大）（下肢管型石膏）", "石膏固定术（大）（胸肩石膏）", "石膏固定术（大）（石膏背心）", "石膏托固定术(大)", "管型石膏固定术(大)", "伊氏架拆除石膏固定术", "包扎固定术", "人工关节脱位复位术"],
    "骨伤制动外固定费（特大）": ["各部位多头带包扎术", "手法牵引复位术", "石膏固定术（特大）", "石膏固定术（特大）（髋人字石膏）", "石膏固定术（特大）（石膏床）", "先天性髋关节脱位手法复位石膏固定术", "石膏托固定术(特大)", "管型石膏固定术(特大)", "伊氏架拆除石膏固定术", "包扎固定术", "石膏背心固定", "先天性髋脱位Ⅰ期石膏固定术", "先天性髋脱位Ⅱ期石膏固定术", "先天性髋脱位Ⅲ期石膏固定术", "髋关节脱位切开复位石膏固定术", "先天性髋脱位术后石膏固定术", "人工关节脱位复位术"],
    "管型石膏固定拆除费": ["石膏拆除术"],
    "骨牵引安装费": ["胸骨牵引术", "胸骨牵引术（胸骨骨折引起的链枷胸的治疗）", "胸骨牵引术（多根肋骨双骨折引起的链枷胸的治疗）", "骨骼牵引术", "颅骨牵引术", "颅骨头环牵引术", "颅骨头环牵引术", "髋关节牵引术", "腕关节牵引术", "颅骨牵引术", "头盆环牵引去除", "儿童牵引带牵引", "颅骨头环固定术", "骨骼牵引术"],
    "皮牵引安装费": ["皮肤牵引术", "皮肤牵引术", "髋关节牵引术", "儿童牵引带牵引", "腕关节牵引术"],
    "四肢骨折内固定费（常规）": ["尺骨人工骨植骨术", "桡骨人工骨植骨术", "尺骨骨骺损伤闭合性复位术", "桡骨骨骺损伤闭合复位术", "孟氏骨折切开复位内固定术", "桡尺骨干骨折切开复位内固定术", "科雷氏骨折切开复位内固定术", "科雷氏骨折切开复位内固定术（史密斯骨折）", "科雷氏骨折切开复位内固定术（巴顿骨折）", "足部骨骨折切开复位内固定术", "足部骨骨折切开复位内固定术（双侧多次骨折酌情加收）", "足部骨骨折切开复位内固定术（关节内骨折）", "跟骨骨折切开复位撬拨术", "锁骨骨折切开复位内固定术", "手部掌指骨骨折切开复位内固定术", "尺骨鹰嘴骨折切开复位内固定术", "尺骨鹰嘴骨折切开复位内固定术（骨骺分离）", "桡骨头骨折切开复位内固定术", "桡骨头骨折切开复位内固定术（桡骨颈部骨折）", "内外踝骨折切开复位内固定术", "三踝骨折切开复位内固定术", "距骨骨折伴脱位切开复位内固定术", "舟骨骨折切开复位内固定术", "月骨骨折切开复位内固定术", "手部关节内骨折切开复位内固定术", "本氏(Bennet)骨折切开复位内固定术", "髌骨骨折切开复位内固定术", "尺桡骨骨折不愈合切开植骨内固定术", "胫腓骨骨折不愈合切开植骨内固定术", "舟骨骨折不愈合植骨术", "舟骨骨折不愈合切开植骨术+桡骨茎突切除术", "腓骨骨折切开复位内固定术", "先天性锁骨假关节切除植骨内固定术", "月骨骨折不愈合血管植入术", "月骨骨折不愈合血管植入术（缺血坏死）", "肩胛骨骨折切开复位内固定术", "股骨颈骨折切开复位带血管组织移植术", "陈旧锁骨骨折切开复位内固定术", "陈旧肩胛骨骨折切开复位内固定术", "肩胛盂骨损伤复位内固定术", "经关节镜足踝部骨折内固定术", "陈旧孟氏骨折切开复位内固定术", "肘关节内骨折切开复位固定术", "肘关节剥脱性骨软骨炎切开复位固定术", "陈旧肘关节骨折切开复位内固定术", "经关节镜肘关节内骨折复位固定术", "尺骨干骨折闭合复位钢板螺丝钉内固定术", "尺骨干骨折闭合复位髓内针内固定术", "陈旧尺骨干骨折闭合复位髓内针内固定术", "尺骨干骨折切开复位内固定术", "陈旧尺骨干骨折切开复位内固定术", "尺骨干骨折切开复位髓内针内固定术", "陈旧尺骨干骨折切开复位髓内针内固定术", "尺骨冠状突骨折切开复位内固定术", "尺骨近端骨折伴肱桡关节脱位切开复位内固定术", "尺骨鹰嘴骨折闭合复位内固定术", "陈旧尺骨鹰嘴骨折切开复位内固定术", "经关节镜尺骨茎突骨折复位内固定术", "桡骨干骨折闭合复位钢板螺丝钉内固定术", "桡骨干骨折闭合复位髓内针内固定术", "桡骨干骨折切开复位钢板螺丝钉内固定术", "陈旧桡骨干骨折切开复位内固定术", "桡骨干骨折切开复位髓内针内固定术", "陈旧桡骨干骨折切开复位髓内针内固定术", "经关节镜桡骨远端骨折复位内固定术", "桡骨头骨折切开复位内固定术", "陈旧桡骨头骨折切开复位内固定术", "桡骨远端骨折切开复位内固定术", "陈旧桡骨远端骨折切开复位内固定术", "掌/指骨骨折切开复位固定术", "掌/指骨关节内骨折切开复位固定术", "月骨骨折切开复位内固定术", "陈旧月骨骨折切开复位内固定吻合血管的骨瓣移植术", "陈旧月骨骨折切开复位内固定植骨术", "经关节镜舟骨骨折不愈合内固定植骨术", "第一掌骨基底部骨折切开复位固定术", "髋关节假体周围骨折内固定术", "双反牵引器微创骨折内固定术", "皮隆骨折切开复位内固定术", "舟骨骨折切开复位内固定术", "舟状骨骨折闭合复位内固定术", "髌骨骨折切开复位内固定术", "陈旧髌骨骨折切开复位内固定术", "髌骨骨折闭合复位内固定术", "陈旧髌骨骨折闭合复位内固定术", "经关节镜髌骨骨折复位内固定术", "腓骨骨折切开复位钢板螺丝钉内固定术", "陈旧腓骨骨折切开复位钢板螺丝钉内固定术", "腓骨骨折闭合复位髓内针内固定术", "腓骨骨折闭合复位钢板螺丝钉内固定术", "腓骨骨折切开复位髓内针内固定术", "跟骨骨折切开复位内固定术", "陈旧跟骨骨折切开复位内固定术", "距骨骨折闭合复位内固定术", "距骨骨折切开复位内固定术", "踝关节骨折切开复位内固定术", "陈旧踝关节骨折切开复位内固定术", "跖骨骨折切开复位内固定术", "陈旧跖骨骨折切开复位内固定术", "跖骨骨折闭合复位内固定术", "趾骨骨折闭合复位内固定术", "趾骨骨折切开复位内固定术", "陈旧趾骨骨折切开复位内固定术", "肱骨远端骨骺分离复位内固定术", "经关节镜舟骨复位固定术", "指/趾清创短缩缝合术", "股骨骨骺损伤开放性复位术", "股骨远端骨骺损伤闭合性复位术", "腓骨骨骺损伤闭合复位术", "跟骨骨折闭合复位撬拨固定术", "经关节镜踝关节骨折复位术", "关节骨软骨骨折复位内固定术", "关节镜下关节骨软骨骨折复位内固定术", "第一掌骨基底部骨折脱位闭合复位内固定术", "撕脱骨折切开复位内固定术", "桡骨尺骨切断术", "骨折脱位复位钢针固定术"],
    "关节修复重建费（小关节）": ["指间关节侧副韧带止点重建术", "指间关节侧副韧带紧缩缝合术", "掌板修复术", "指关节软骨重建术", "经关节镜跖趾软骨修复术", "掌板紧缩术", "掌指关节掌板固定术", "足关节囊缝合术", "指间关节侧副韧带重建术", "关节骨软骨损伤修复术", "关节骨软骨损伤修复术（骨软骨移植）", "关节骨软骨损伤修复术（骨膜移植）", "关节骨软骨损伤修复术（微骨骨折）", "指间或掌指关节侧副韧带修补术", "指间或掌指关节侧副韧带修补术（关节囊修补）", "股骨髁间窝成形术", "关节镜下骨软骨镶嵌植骨术", "平足距下制动术", "经关节镜肩关节盂成形术", "肩袖小撕裂缝合术", "肩袖大撕裂缝合术", "经关节镜肩袖肌腱缝合术", "喙突联合肌腱重建肩盂稳定术", "功能性肌肉移植肘关节功能重建术", "经关节镜肩胛下肌腱缝合术", "腕横韧带重建术", "经关节镜肩关节前下后盂唇修复术", "功能性肌肉移植肩外展功能重建术", "肘关节韧带修复术", "髌骨脱位伸膝装置重建术", "膝关节陈旧性内外侧副韧带重建术", "膝关节后外复合体重建术", "前交叉韧带重建翻修术", "髌骨内侧支持带缝合紧缩术"],
    "关节修复重建费（大关节）": ["髋关节脱位切开复位石膏固定术", "切开股四头肌成形术", "急性膝关节前后十字韧带破裂修补术", "急性膝关节前后十字韧带破裂修补术（经膝关节镜加收）", "膝关节陈旧性前十字韧带重建术", "膝关节陈旧性前十字韧带重建术（经膝关节镜加收）", "膝关节陈旧性后十字韧带重建术", "膝关节陈旧性后十字韧带重建术（经膝关节镜加收）", "膝关节陈旧性内外侧副韧带重建术", "关节骨软骨损伤修复术", "关节骨软骨损伤修复术（骨软骨移植）", "关节骨软骨损伤修复术（骨膜移植）", "关节骨软骨损伤修复术（微骨折）", "踝关节稳定手术", "肘关节稳定术", "股四头肌成形术", "髌韧带成形术", "髌韧带成形术（髌韧带断裂直接缝合术）", "髌韧带成形术（髌韧带远方移位术）", "髌韧带成形术（髌韧带止点移位术）", "髌韧带成形术（髌韧带断裂重建术）", "髌韧带成形术（人工髌腱成形术）", "胫骨结节垫高术", "伸膝装置重建术", "肩外展功能重建术", "肩外展功能重建术（肩峰下减压）", "肩外展功能重建术（肩峰成形术）", "髌骨脱位成形术", "肩袖破裂修补术", "肩袖破裂修补术（前盂唇损伤修补术（BANKART））", "肩袖破裂修补术（上盂唇撕裂修复术（SLAR））", "肩袖破裂修补术（盂唇修复术）", "髋关节盂唇修补术", "关节镜下踝关节韧带修补术", "肋软骨移植修复关节软骨缺损术", "经关节镜肩胛下肌腱缝合术", "腕横韧带重建术", "经关节镜肩关节前下后盂唇修复术", "功能性肌肉移植肩外展功能重建术", "肘关节韧带修复术", "髌骨脱位伸膝装置重建术", "膝关节陈旧性内外侧副韧带重建术", "膝关节后外复合体重建术", "前交叉韧带重建翻修术", "髌骨内侧支持带缝合紧缩术", "髌韧带成形术", "腕关节韧带紧缩术", "腕关节韧带止点重建术", "腕关节韧带重建术", "肩胛盂植骨修复术", "肩锁关节脱位重建术", "肩锁关节脱位喙锁韧带修复重建术", "经关节镜肩锁关节脱位喙锁韧带修复重建术", "肩袖撕裂切开缝合止点重建术", "肩袖损伤重建术", "带血管神经肌/皮瓣移位肩外展功能重建术", "经关节镜肱骨外上髁炎清理重建术", "陈旧肘关节损伤修复术", "环状韧带修复重建术", "肘关节内侧稳定重建术", "肘关节内侧陈旧损伤稳定重建术", "肘关节外侧稳定重建术", "肘关节外侧陈旧损伤稳定重建术", "肘关节屈伸功能重建术", "经关节镜肘关节内侧稳定重建术", "经关节镜肘关节内侧陈旧损伤稳定重建术", "经关节镜肘关节外侧稳定重建术", "经关节镜肘关节外侧陈旧损伤稳定重建术", "桡尺远侧关节韧带重建术", "经关节镜外侧半月板腘肌囊紧缩术", "膝关节半月板胫骨韧带切开重建术", "膝后内复合体修复重建术", "经关节镜膝后外复合体修复重建术", "经关节镜髌骨内侧支持带缝合紧缩术", "髌骨内侧髌股韧带重建术", "膝后交叉韧带切开重建术", "膝内侧副韧带修复重建术", "膝前交叉韧带切开重建术", "膝外侧副韧带修复重建术", "经关节镜膝后交叉韧带单束重建术", "经关节镜膝后交叉韧带多束重建术", "经关节镜膝前交叉韧带单束重建术", "经关节镜膝前交叉韧带多束重建术", "陈旧胫腓韧带重建术", "踝关节韧带损伤重建术", "陈旧踝关节韧带损伤重建术", "经关节镜踝关节韧带重建术", "经关节镜肩袖射频打孔激活术", "经关节镜肩袖间隙闭合术", "肩袖损伤修补术", "经关节镜肩关节关节囊皱缩术", "经关节镜肩关节盂唇缝合固定术", "经关节镜肩胛盂骨性损伤复位内固定术", "肩关节关节囊折叠缝合术", "经关节镜肩关节关节囊折叠缝合术", "经关节镜肘关节剥脱性骨软骨炎复位固定术", "经关节镜肘软骨细胞移植术", "经关节镜肘异体骨软骨移植术", "经关节镜肘自体骨软骨移植术", "伸肌支持带缝合术", "经关节镜腕韧带缝合术", "髋臼盂唇缝合术", "经关节镜髋臼盂唇缝合术", "膝关节切开关节骨软骨移植术", "膝关节自体软骨细胞移植术", "膝关节切开骨膜移植术", "伸膝装置重建术", "经关节镜膝关节骨膜移植术", "经关节镜膝关节骨软骨移植术", "经关节镜膝后交叉韧带下止点撕脱骨折复位固定术", "经关节镜膝前交叉韧带下止点撕脱骨折复位固定术", "髌韧带缝合术", "膝内侧副韧带缝合修补术", "膝外侧副韧带缝合修补术", "经关节镜膝后交叉韧带断裂翻修术", "经关节镜膝前交叉韧带断裂翻修术", "陈旧髌腱断裂翻修术", "踝关节囊缝合术", "踝关节韧带修补术", "经关节镜踝关节骨软骨移植术"],
    "腕关节三角软骨复合体重建费": ["腕关节三角软骨复合体重建术", "腕关节三角软骨复合体重建术（部分切除）", "腕关节三角软骨复合体重建术（全切）", "开放腕关节三角纤维软骨部分切除术", "经关节镜腕三角纤维软骨复合体止点重建术", "经关节镜腕三角纤维软骨切除术", "腕横韧带修复术", "经关节镜腕三角纤维软骨缝合修补术", "三角纤维软骨盘缝合术", "手/腕关节软骨修复术"],
    "关节脱位内固定费（小关节）": ["腕掌/掌指/指间关节脱位切开复位内固定术", "中足骨折脱位闭合复位内固定术", "陈旧中足骨折脱位闭合复位内固定术", "第一掌骨基底部骨折脱位闭合复位内固定术", "人工关节脱位复位术", "手部关节脱位切开复位内固定术", "手部关节脱位切开复位内固定术（手部腕掌关节）", "手部关节脱位切开复位内固定术（掌指关节）", "手部关节脱位切开复位内固定术（指间关节）"],
    "关节脱位内固定费（大关节）": ["桡骨头脱位切开复位术", "肩关节脱位切开复位术", "髋关节脱位切开复位术", "肩锁关节脱位切开复位内固定术", "腕关节韧带缝合术", "腕骨脱位切开复位内固定术", "经腕舟骨月骨周围脱位切开复位内固定术", "月骨脱位切开复位固定术", "陈旧性肘关节脱位切开复位术", "胸锁关节脱位切开复位内固定术", "骶髂关节脱位切开复位内固定术", "髋关节脱位切开复位骨盆截骨内固定术", "中足骨折脱位切开复位内固定术", "陈旧中足骨折脱位切开复位内固定术", "肩锁关节脱位切开复位内固定术", "肩锁关节脱位切开复位内固定术（肩锁关节成形）", "肩锁关节脱位切开复位内固定术（韧带重建术）", "胸锁关节脱位切开复位内固定术", "肩关节脱位切开复位术", "肩关节脱位切开复位术（陈旧脱位加收）", "陈旧性肘关节前脱位切开复位术", "陈旧性肘关节前脱位切开复位术（桡骨小头脱位）", "髋关节脱位切开复位术", "先天性髋关节脱位切开复位石膏固定术", "先天性膝关节脱位矫正术"],
    "关节松解费（小关节）": ["腕掌/掌指关节松解术", "掌指关节侧副韧带切断术", "手部关节松解术", "缩窄性腱鞘炎切开术", "先天性束带综合征矫形术", "掌筋膜挛缩切除术", "侧副韧带挛缩切断术", "小肌肉挛缩切断术"],
    "关节松解费（大关节）": ["网球肘松解术", "髌骨半脱位外侧切开松解术", "髌骨半脱位外侧切开松解术（髌韧带挛缩松解、前（后）交叉韧带紧缩）", "上肢关节松解术", "上肢关节松解术（肘部）", "上肢关节松解术（腕部）", "上肢关节松解术（肩部）", "下肢关节松解术", "下肢关节松解术（膝部）", "下肢关节松解术（踝部）", "下肢关节松解术（足部）", "下肢关节松解术（髋部）", "上肢关节松解术", "肩关节前关节囊松解术", "经关节镜肩关节粘连松解术", "膝关节切开松解术", "经关节镜膝关节粘连松解术", "经关节镜髌骨外侧支持带松解术", "肩关节松解术", "肘关节松解术", "肘关节骨痂切除松解术", "肘关节闭合松解术", "网球肘松解术", "肘关节粘连松解术", "经关节镜肘关节粘连松解术", "开放腕关节松解术", "经关节镜腕关节松解术", "下肢关节松解术", "髋关节松解术", "冈盂韧带松解术", "经关节镜冈盂韧带松解术", "髌骨外侧支持带松解术", "经关节镜髋关节松解术"],
    "关节融合费（小关节）": ["指间关节融合术", "跟骰关节融合术", "近侧趾间关节融合术", "近侧趾间关节融合术（近节趾骨背侧契形截骨手术）", "拇指/掌指/指间关节融合术", "掌指关节融合术", "跗骨间融合术", "第二跖骨头成形术", "指间关节融合术"],
    "关节融合费（大关节）": ["腕关节融合术", "肘关节融合术", "先天性胫骨缺如胫骨上端膝关节融合术", "踝关节融合手术", "踝关节融合手术（四关节融合术加收）", "踝关节融合手术（三关节融合术）", "踝关节融合手术（胫关节融合术）", "踝关节融合手术（距关节融合术）", "桡尺远侧关节融合术", "桡关节融合术", "胫腓骨远端融合术", "局限性腕骨融合术", "肘关节叉状成形术", "肘关节融合术", "四肢关节感染性病灶清除植骨融合术", "跟骰关节融合术", "肩关节融合术", "月骨切除舟头关节融合术", "桡尺远侧关节融合术", "开放桡腕关节融合术", "开放桡月关节融合术", "开放桡舟关节融合术", "开放腕骨间关节融合术", "开放腕关节融合术", "腕掌关节融合术", "经关节镜腕掌关节融合术", "腕中关节融合术", "经关节镜腕骨间关节融合术", "胫腓骨远端融合术", "足关节融合术", "足部三关节融合术", "踝关节融合术", "踝部四关节融合术", "距下关节融合术", "骶髂关节融合术", "髋关节融合术", "膝人工关节取出关节融合术", "经关节镜踝关节融合术"],
    "人工关节置换费（小关节）": ["腕掌/掌指/指间人工关节置换术", "人工趾间关节置换术", "第一腕掌人工关节置换术", "人工跖趾关节置换术", "人工跖趾关节置换术", "人工跖趾关节置换术（人工跖趾关节置换术）", "手部人工关节置换术", "手部人工关节置换术（指间关节）", "手部人工关节置换术（掌指关节）", "手部人工关节置换术（腕掌关节）"],
    "人工关节置换费（大关节）": ["人工桡骨头月骨置换术", "人工全肩关节置换术", "人工全肩关节置换术（再置换加收）", "人工肱骨头置换术", "人工肘关节置换术", "人工肘关节置换术（再置换加收）", "人工腕关节置换术", "人工腕关节置换术（再置换加收）", "人工全髋关节置换术", "人工全髋关节置换术（再置换加收）", "人工股骨头置换术", "人工膝关节表面置换术", "人工膝关节表面置换术（再置换加收）", "人工膝关节绞链式置换术", "人工膝关节绞链式置换术（再置换加收）", "人工踝关节置换术", "人工踝关节置换术（再置换加收）", "人工髌股关节置换术", "髋关节表面置换术", "人工全膝关节翻修术+腓肠肌肌瓣创面修复术", "人工肱骨头置换术", "腕人工关节置换术", "全肘人工关节置换术", "人工腕关节置换术", "全髋人工关节置换术", "全髋人工关节置换联合截骨术", "全髋人工关节置换联合植骨术", "髋关节表面置换术", "人工股骨头置换术", "全膝人工关节置换术", "全膝人工关节置换联合截骨术", "全膝关节置换联合植骨/垫片加强术", "膝关节单髁置换术", "膝关节部分置换术", "膝关节髌骨表面置换术", "全肩关节置换术", "反式人工肩关节置换术", "人工桡骨头置换术", "全髋人工关节翻修联合内固定术", "髌股关节置换术", "人工全踝关节置换术", "膝关节双间室置换术"],
}

# ============================================
# 核心匹配引擎（纯Python，无pandas）
# ============================================

class SurgeryCodeMatcher:
    def __init__(self, json_path):
        self.data = self._load_json(json_path)
        self.mapping = PDF_MAPPINGS
        self._build_index()

    def _load_json(self, path):
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def _build_index(self):
        self.search_entries = []
        for row in self.data:
            code = row['code']
            name = row['name']
            price = row['price']
            unit = row['unit']
            desc = row['desc']
            note = row['note']

            self.search_entries.append({
                'type': 'main', 'code': code, 'name': name, 'price': price,
                'unit': unit, 'desc': desc, 'note': note,
                'search_text': f"{name} {desc} {note}", 'parent': None
            })

            if name in self.mapping:
                for sub_name in self.mapping[name]:
                    self.search_entries.append({
                        'type': 'sub', 'code': code, 'name': sub_name, 'price': price,
                        'unit': unit, 'desc': desc, 'note': note,
                        'search_text': f"{name} {sub_name} {desc}", 'parent': name
                    })

    def _expand_query(self, query):
        expanded = query
        for term, synonyms in BODY_PART_SYNONYMS.items():
            if term in query or any(s in query for s in synonyms):
                expanded += " " + " ".join([term] + synonyms)
        for term, synonyms in PROCEDURE_SYNONYMS.items():
            if term in query or any(s in query for s in synonyms):
                expanded += " " + " ".join([term] + synonyms)
        return expanded

    def _score(self, query, text):
        q = query.lower()
        t = text.lower()
        stop_words = {'的', '了', '和', '或', '与', '有', '进行', '手术', '治疗'}
        q_words = [w for w in q.replace('，', ' ').replace('、', ' ').replace('/', ' ').split() 
                   if w not in stop_words and len(w) > 1]
        t_words = set(t.replace('，', ' ').replace('、', ' ').replace('/', ' ').split())
        if not q_words:
            return 0
        score = 0
        matched = 0
        for word in q_words:
            if word in t_words:
                score += 10
                matched += 1
            elif any(word in tw for tw in t_words):
                score += 5
                matched += 0.5
            elif word in t:
                score += 3
                matched += 0.3
        match_rate = matched / len(q_words)
        score *= (0.5 + match_rate)
        return min(score, 100)

    def search(self, query, top_n=10):
        expanded_query = self._expand_query(query)
        scored_entries = []
        for entry in self.search_entries:
            score = self._score(expanded_query, entry['search_text'])
            if score > 5:
                scored_entries.append((score, entry))
        scored_entries.sort(key=lambda x: x[0], reverse=True)

        seen_codes = set()
        results = []
        for score, entry in scored_entries:
            key = entry['code'] + "_" + entry['name']
            if key not in seen_codes:
                seen_codes.add(key)
                results.append({
                    '手术编码': entry['code'],
                    '手术名称': entry['name'],
                    '匹配度': f"{score:.1f}",
                    '价格': f"{entry['price']:.0f}" if entry['price'] is not None else '见说明',
                    '计价单位': entry['unit'],
                    '类型': '主项目' if entry['type'] == 'main' else f"扩展项（{entry['parent']}）",
                    '服务产出': entry['desc'][:50] + "..." if len(entry['desc']) > 50 else entry['desc'],
                    '计价说明': entry['note'][:60] + "..." if len(str(entry['note'])) > 60 else str(entry['note'])
                })
                if len(results) >= top_n:
                    break
        return results


# ============================================
# GUI界面
# ============================================

class SurgeryCodeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("手术收费代码智能匹配系统")
        self.root.geometry("1200x700")
        self.root.minsize(1000, 600)

        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.style.configure('TFrame', background='#f0f0f0')
        self.style.configure('TLabel', background='#f0f0f0', font=('Microsoft YaHei', 10))
        self.style.configure('TButton', font=('Microsoft YaHei', 10))
        self.style.configure('Header.TLabel', font=('Microsoft YaHei', 14, 'bold'))

        self.matcher = None
        self._init_engine()
        self._build_ui()

    def _init_engine(self):
        possible_paths = [
            JSON_PATH,
            os.path.join(os.path.dirname(sys.executable), JSON_PATH),
            os.path.join(os.path.dirname(__file__), JSON_PATH),
            os.path.join(os.getcwd(), JSON_PATH),
        ]

        found_path = None
        for path in possible_paths:
            if os.path.exists(path):
                found_path = path
                break

        if found_path:
            try:
                self.matcher = SurgeryCodeMatcher(found_path)
                self.status_text = f"✅ 数据加载成功 | 共索引 {len(self.matcher.search_entries)} 条记录"
            except Exception as e:
                self.status_text = f"❌ 数据加载失败: {str(e)}"
        else:
            self.status_text = f"❌ 找不到数据文件 '{JSON_PATH}'，请放在程序同目录下"

    def _build_ui(self):
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.pack(fill=tk.BOTH, expand=True)

        title = ttk.Label(main_frame, text="🏥 手术收费代码智能匹配系统", style='Header.TLabel')
        title.pack(pady=(0, 5))

        subtitle = ttk.Label(main_frame, text="基于上海市医疗服务价格项目立项指南（2025年6月30日执行）", font=('Microsoft YaHei', 9))
        subtitle.pack(pady=(0, 10))

        search_frame = ttk.Frame(main_frame)
        search_frame.pack(fill=tk.X, pady=(0, 10))

        ttk.Label(search_frame, text="手术描述:", font=('Microsoft YaHei', 11)).pack(side=tk.LEFT, padx=(0, 5))

        self.search_entry = ttk.Entry(search_frame, font=('Microsoft YaHei', 11), width=60)
        self.search_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        self.search_entry.bind('<Return>', lambda e: self._do_search())

        search_btn = ttk.Button(search_frame, text="🔍 搜索", command=self._do_search, width=10)
        search_btn.pack(side=tk.LEFT, padx=(0, 5))

        clear_btn = ttk.Button(search_frame, text="清空", command=self._clear, width=8)
        clear_btn.pack(side=tk.LEFT)

        quick_frame = ttk.Frame(main_frame)
        quick_frame.pack(fill=tk.X, pady=(0, 10))
        ttk.Label(quick_frame, text="快捷搜索:", font=('Microsoft YaHei', 9)).pack(side=tk.LEFT, padx=(0, 5))

        quick_queries = ["桡骨远端骨折", "膝关节置换", "腰椎减压", "髋关节骨折", "跟骨骨折", "肩关节脱位"]
        for q in quick_queries:
            btn = tk.Button(quick_frame, text=q, font=('Microsoft YaHei', 9),
                          bg='#e0e0e0', relief=tk.FLAT, cursor='hand2',
                          command=lambda x=q: self._quick_search(x))
            btn.pack(side=tk.LEFT, padx=2)

        tree_frame = ttk.Frame(main_frame)
        tree_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 5))

        vsb = ttk.Scrollbar(tree_frame, orient="vertical")
        hsb = ttk.Scrollbar(tree_frame, orient="horizontal")

        columns = ('编码', '名称', '价格', '单位', '类型', '匹配度', '说明')
        self.tree = ttk.Treeview(tree_frame, columns=columns, show='headings',
                                yscrollcommand=vsb.set, xscrollcommand=hsb.set, height=20)

        vsb.config(command=self.tree.yview)
        hsb.config(command=self.tree.xview)

        self.tree.heading('编码', text='手术编码')
        self.tree.heading('名称', text='手术名称')
        self.tree.heading('价格', text='价格(元)')
        self.tree.heading('单位', text='计价单位')
        self.tree.heading('类型', text='类型')
        self.tree.heading('匹配度', text='匹配度')
        self.tree.heading('说明', text='计价说明')

        self.tree.column('编码', width=120, anchor='center')
        self.tree.column('名称', width=280, anchor='w')
        self.tree.column('价格', width=80, anchor='center')
        self.tree.column('单位', width=70, anchor='center')
        self.tree.column('类型', width=150, anchor='w')
        self.tree.column('匹配度', width=70, anchor='center')
        self.tree.column('说明', width=300, anchor='w')

        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        vsb.pack(side=tk.RIGHT, fill=tk.Y)
        hsb.pack(side=tk.BOTTOM, fill=tk.X)

        self.tree.bind('<Double-1>', self._on_double_click)

        self.status_var = tk.StringVar(value=self.status_text)
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, font=('Microsoft YaHei', 9), foreground='#555')
        status_bar.pack(fill=tk.X, pady=(5, 0))

        tip = ttk.Label(main_frame, text="💡 提示: 输入手术描述后按回车或点击搜索 | 双击表格行可复制编码到剪贴板",
                       font=('Microsoft YaHei', 9), foreground='#888')
        tip.pack(fill=tk.X, pady=(5, 0))

        self.search_entry.focus_set()

    def _do_search(self):
        query = self.search_entry.get().strip()
        if not query:
            messagebox.showwarning("提示", "请输入手术描述")
            return
        if not self.matcher:
            messagebox.showerror("错误", "数据未加载，请检查数据文件是否存在")
            return

        for item in self.tree.get_children():
            self.tree.delete(item)

        results = self.matcher.search(query, top_n=20)

        if not results:
            self.status_var.set(f"未找到 '{query}' 的匹配结果，请尝试更简洁的关键词")
            return

        for r in results:
            self.tree.insert('', tk.END, values=(
                r['手术编码'], r['手术名称'], r['价格'], r['计价单位'],
                r['类型'], r['匹配度'], r['计价说明'] if r['计价说明'] != 'nan' else ''
            ))

        self.status_var.set(f"✅ '{query}' 找到 {len(results)} 条结果")

    def _quick_search(self, query):
        self.search_entry.delete(0, tk.END)
        self.search_entry.insert(0, query)
        self._do_search()

    def _clear(self):
        self.search_entry.delete(0, tk.END)
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.status_var.set(self.status_text)
        self.search_entry.focus_set()

    def _on_double_click(self, event):
        item = self.tree.selection()[0]
        code = self.tree.item(item, 'values')[0]
        self.root.clipboard_clear()
        self.root.clipboard_append(code)
        self.status_var.set(f"📋 已复制编码: {code}")


def main():
    root = tk.Tk()
    app = SurgeryCodeApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
