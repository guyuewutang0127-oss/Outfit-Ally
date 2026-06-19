#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""预置的穿搭组件规则库，用于生成不同场景的多样化搭配"""

from __future__ import annotations

from typing import Dict, List

SCENE_RULES: Dict[str, Dict[str, object]] = {
    "commute": {
        "label": "日常通勤",
        "base_style_tags": ["专业", "干练", "舒适"],
        "notes": [
            "保持衣物挺括，鞋履建议带少量跟或平底乐福以兼顾舒适",
            "可随身携带薄款针织外搭，应对办公室空调温差",
            "包袋建议选择结构型，容纳电脑及文件",
        ],
        "components": {
            "tops": [
                {"name": "修身白衬衫", "materials": ["棉"], "tags": ["经典", "可叠穿"], "temp": {"min": 10, "max": 32}},
                {"name": "浅灰高领针织", "materials": ["羊毛混纺"], "tags": ["秋冬", "柔软"], "temp": {"min": -2, "max": 20}},
                {"name": "雾蓝真丝衬衫", "materials": ["真丝"], "tags": ["轻盈", "夏季"], "temp": {"min": 14, "max": 30}},
                {"name": "黑色无袖针织", "materials": ["粘胶"], "tags": ["可叠穿", "夏季"], "temp": {"min": 18, "max": 35}},
                {"name": "奶油色短款开衫", "materials": ["羊绒"], "tags": ["层次", "秋季"], "temp": {"min": 6, "max": 24}},
                {"name": "条纹棉质衬衫", "materials": ["棉"], "tags": ["轻松", "通勤"], "temp": {"min": 12, "max": 30}},
            ],
            "bottoms": [
                {"name": "深灰烟管裤", "materials": ["羊毛"], "tags": ["高腰", "显瘦"], "temp": {"min": 0, "max": 26}},
                {"name": "海军蓝阔腿裤", "materials": ["醋酸"], "tags": ["流畅", "显腿长"], "temp": {"min": 10, "max": 32}},
                {"name": "高腰A字裙", "materials": ["羊毛"], "tags": ["优雅", "秋冬"], "temp": {"min": -5, "max": 22}},
                {"name": "米色锥形裤", "materials": ["棉麻"], "tags": ["清爽", "夏季"], "temp": {"min": 16, "max": 35}},
                {"name": "黑色九分西裤", "materials": ["混纺"], "tags": ["基础", "百搭"], "temp": {"min": 8, "max": 30}},
                {"name": "炭灰直筒牛仔", "materials": ["丹宁"], "tags": ["商务休闲"], "temp": {"min": 6, "max": 28}},
            ],
            "outers": [
                {"name": "浅驼羊毛大衣", "materials": ["羊毛"], "tags": ["冬季", "保暖"], "temp": {"min": -10, "max": 12}},
                {"name": "海军蓝西装外套", "materials": ["羊毛"], "tags": ["正式"], "temp": {"min": 8, "max": 24}},
                {"name": "灰蓝风衣", "materials": ["防水面料"], "tags": ["春秋", "轻防雨"], "temp": {"min": 10, "max": 26}},
                {"name": "针织披肩", "materials": ["羊绒"], "tags": ["轻暖", "可折叠"], "temp": {"min": 2, "max": 20}},
            ],
            "shoes": [
                {"name": "黑色乐福鞋", "materials": ["皮革"], "tags": ["全天舒适"], "temp": {"min": 6, "max": 32}},
                {"name": "杏色粗跟鞋", "materials": ["皮革"], "tags": ["显高", "稳固"], "temp": {"min": 10, "max": 30}},
                {"name": "切尔西短靴", "materials": ["皮革"], "tags": ["秋冬"], "temp": {"min": -2, "max": 18}},
                {"name": "米色方头穆勒", "materials": ["皮革"], "tags": ["夏季"], "temp": {"min": 18, "max": 35}},
            ],
            "accessories": [
                {"name": "结构型托特包", "tags": ["可装电脑"]},
                {"name": "金色极简耳环", "tags": ["提亮肤色"]},
                {"name": "细框腕表", "tags": ["时间管理"]},
                {"name": "丝质方巾", "tags": ["增添色彩"]},
                {"name": "细腰带", "tags": ["强调腰线"]},
                {"name": "极简胸针", "tags": ["会议场合"]},
            ],
        },
        "color_palettes": [
            {"name": "冷静蓝灰", "colors": ["雾霾蓝", "石墨灰", "象牙白"], "accent": "银色配饰"},
            {"name": "暖驼咖调", "colors": ["燕麦米", "驼色", "棕咖"], "accent": "金色点缀"},
            {"name": "极简黑白", "colors": ["黑", "白", "银灰"], "accent": "珍珠细节"},
        ],
    },
    "meeting": {
        "label": "正式会议",
        "base_style_tags": ["正式", "庄重", "权威"],
        "notes": [
            "建议选择挺括面料，保持整体线条干净利落",
            "颜色可偏稳重或低饱和，避免过多花纹",
            "鞋履需维护光亮，体现对场合的尊重",
        ],
        "components": {
            "tops": [
                {"name": "白色真丝衬衫", "materials": ["真丝"], "tags": ["丝滑", "高级感"], "temp": {"min": 12, "max": 30}},
                {"name": "米色羊毛高领", "materials": ["羊毛"], "tags": ["秋冬保暖"], "temp": {"min": -4, "max": 20}},
                {"name": "深蓝缎面衬衫", "materials": ["缎面"], "tags": ["晚间会议"], "temp": {"min": 10, "max": 28}},
                {"name": "黑色修身背心", "materials": ["羊毛"], "tags": ["层次"], "temp": {"min": 8, "max": 26}},
            ],
            "bottoms": [
                {"name": "同色西装裤", "materials": ["羊毛"], "tags": ["套装"], "temp": {"min": 0, "max": 28}},
                {"name": "深灰铅笔裙", "materials": ["羊毛"], "tags": ["女性化"], "temp": {"min": 4, "max": 26}},
                {"name": "黑色羊毛长裤", "materials": ["羊毛"], "tags": ["冬季"], "temp": {"min": -6, "max": 20}},
            ],
            "outers": [
                {"name": "双排扣西装外套", "materials": ["羊毛"], "tags": ["标准套装"], "temp": {"min": 6, "max": 24}},
                {"name": "结构型斗篷大衣", "materials": ["羊毛"], "tags": ["高阶"], "temp": {"min": -2, "max": 16}},
                {"name": "腰带式风衣", "materials": ["防泼水"], "tags": ["春秋"], "temp": {"min": 10, "max": 25}},
            ],
            "shoes": [
                {"name": "黑色尖头高跟鞋", "materials": ["皮革"], "tags": ["显高"], "temp": {"min": 6, "max": 30}},
                {"name": "酒红色中跟鞋", "materials": ["皮革"], "tags": ["亮点"], "temp": {"min": 8, "max": 28}},
                {"name": "黑色皮质短靴", "materials": ["皮革"], "tags": ["秋冬"], "temp": {"min": -4, "max": 18}},
            ],
            "accessories": [
                {"name": "皮质公文包", "tags": ["存放文件"]},
                {"name": "金属胸针", "tags": ["焦点"]},
                {"name": "珍珠耳钉", "tags": ["稳重"]},
                {"name": "纤细手链", "tags": ["柔化线条"]},
            ],
        },
        "color_palettes": [
            {"name": "深海蓝调", "colors": ["海军蓝", "象牙白", "银"], "accent": "银色胸针"},
            {"name": "黑金典雅", "colors": ["黑", "金", "象牙"], "accent": "金属配饰"},
            {"name": "炭灰烟粉", "colors": ["炭灰", "烟粉", "白"], "accent": "珍珠点缀"},
        ],
    },
    "date": {
        "label": "约会出行",
        "base_style_tags": ["浪漫", "轻盈", "亲和"],
        "notes": [
            "保持柔和或富有层次的配色，营造亲近感",
            "材质可选择真丝、雪纺、针织等带有触感的面料",
            "适当加入小亮点，如丝巾或饰品，凸显个性",
        ],
        "components": {
            "tops": [
                {"name": "雾紫真丝衬衫", "materials": ["真丝"], "tags": ["柔软"], "temp": {"min": 14, "max": 30}},
                {"name": "奶白露肩针织", "materials": ["羊毛"], "tags": ["女性化"], "temp": {"min": 6, "max": 24}},
                {"name": "粉杏吊带", "materials": ["缎面"], "tags": ["夏季"], "temp": {"min": 20, "max": 36}},
                {"name": "薄荷开衫", "materials": ["棉"], "tags": ["轻薄外搭"], "temp": {"min": 12, "max": 28}},
                {"name": "烟粉羊绒毛衣", "materials": ["羊绒"], "tags": ["冬季"], "temp": {"min": -4, "max": 16}},
            ],
            "bottoms": [
                {"name": "花瓣裙摆连衣裙", "materials": ["雪纺"], "tags": ["一体", "春夏"], "temp": {"min": 18, "max": 34}},
                {"name": "缎面半裙", "materials": ["缎面"], "tags": ["轻盈"], "temp": {"min": 12, "max": 30}},
                {"name": "百褶长裙", "materials": ["雪纺"], "tags": ["飘逸"], "temp": {"min": 8, "max": 28}},
                {"name": "高腰短裙", "materials": ["棉"], "tags": ["俏皮"], "temp": {"min": 18, "max": 35}},
                {"name": "丝绒连衣裙", "materials": ["丝绒"], "tags": ["夜间"], "temp": {"min": 6, "max": 20}},
            ],
            "outers": [
                {"name": "短款小香外套", "materials": ["花呢"], "tags": ["法式"], "temp": {"min": 8, "max": 22}},
                {"name": "披肩式针织", "materials": ["羊绒"], "tags": ["轻暖"], "temp": {"min": 4, "max": 18}},
                {"name": "轻薄风衣", "materials": ["棉"], "tags": ["春秋"], "temp": {"min": 12, "max": 26}},
                {"name": "短款机车皮夹克", "materials": ["皮革"], "tags": ["酷感"], "temp": {"min": 6, "max": 22}},
            ],
            "shoes": [
                {"name": "细带凉鞋", "materials": ["皮革"], "tags": ["夏季"], "temp": {"min": 20, "max": 36}},
                {"name": "猫跟鞋", "materials": ["皮革"], "tags": ["优雅"], "temp": {"min": 10, "max": 30}},
                {"name": "玛丽珍鞋", "materials": ["漆皮"], "tags": ["复古"], "temp": {"min": 8, "max": 26}},
                {"name": "短靴", "materials": ["皮革"], "tags": ["秋冬"], "temp": {"min": -2, "max": 20}},
            ],
            "accessories": [
                {"name": "珍珠耳环", "tags": ["柔和光泽"]},
                {"name": "丝质发带", "tags": ["点缀头型"]},
                {"name": "亮片手拿包", "tags": ["夜间氛围"]},
                {"name": "藤编小包", "tags": ["日间约会"]},
                {"name": "叠戴项链", "tags": ["层次感"]},
            ],
        },
        "color_palettes": [
            {"name": "柔雾粉紫", "colors": ["雾紫", "粉杏", "奶白"], "accent": "珍珠配饰"},
            {"name": "薄荷柠檬", "colors": ["薄荷绿", "柠檬黄", "象牙白"], "accent": "透明质感饰物"},
            {"name": "夜色莓果", "colors": ["酒红", "黑", "金"], "accent": "亮片包袋"},
        ],
    },
    "travel": {
        "label": "旅行度假",
        "base_style_tags": ["舒适", "易打理", "多口袋"],
        "notes": [
            "选择不易起皱、易清洗的面料，便于旅途中打理",
            "鞋履以舒适耐走为主，可搭配可拆卸配饰增加变化",
            "建议分层搭配，方便应对气候变化",
        ],
        "components": {
            "tops": [
                {"name": "速干功能T", "materials": ["功能面料"], "tags": ["透气"], "temp": {"min": 16, "max": 38}},
                {"name": "棉质条纹长袖", "materials": ["棉"], "tags": ["防晒"], "temp": {"min": 12, "max": 30}},
                {"name": "亚麻衬衫", "materials": ["亚麻"], "tags": ["轻盈"], "temp": {"min": 20, "max": 38}},
                {"name": "轻量抓绒上衣", "materials": ["抓绒"], "tags": ["保暖层"], "temp": {"min": -2, "max": 18}},
                {"name": "彩色运动背心", "materials": ["弹力纤维"], "tags": ["多用途"], "temp": {"min": 18, "max": 34}},
            ],
            "bottoms": [
                {"name": "弹力慢跑裤", "materials": ["弹力针织"], "tags": ["长途舒适"], "temp": {"min": 6, "max": 32}},
                {"name": "功能型登山裤", "materials": ["尼龙"], "tags": ["多口袋"], "temp": {"min": -2, "max": 28}},
                {"name": "高腰休闲短裤", "materials": ["棉"], "tags": ["夏季散步"], "temp": {"min": 20, "max": 38}},
                {"name": "轻薄阔腿裤", "materials": ["人造丝"], "tags": ["通风"], "temp": {"min": 18, "max": 32}},
                {"name": "百褶运动裙裤", "materials": ["功能面料"], "tags": ["活力"], "temp": {"min": 16, "max": 34}},
            ],
            "outers": [
                {"name": "轻薄羽绒服", "materials": ["羽绒"], "tags": ["压缩便捷"], "temp": {"min": -10, "max": 12}},
                {"name": "城市风雨衣", "materials": ["防水透气"], "tags": ["防风雨"], "temp": {"min": 6, "max": 24}},
                {"name": "针织连帽外套", "materials": ["棉"], "tags": ["随性"], "temp": {"min": 10, "max": 26}},
                {"name": "轻量牛仔夹克", "materials": ["丹宁"], "tags": ["百搭"], "temp": {"min": 12, "max": 30}},
            ],
            "shoes": [
                {"name": "缓震运动鞋", "materials": ["网布"], "tags": ["长途步行"], "temp": {"min": -2, "max": 38}},
                {"name": "防水徒步鞋", "materials": ["皮革"], "tags": ["户外地形"], "temp": {"min": -6, "max": 26}},
                {"name": "透气凉鞋", "materials": ["橡胶"], "tags": ["海边"], "temp": {"min": 20, "max": 38}},
                {"name": "折叠拖鞋", "materials": ["轻质材料"], "tags": ["酒店"], "temp": {"min": 16, "max": 34}},
            ],
            "accessories": [
                {"name": "多功能双肩包", "tags": ["收纳"], "extra": "含水瓶位"},
                {"name": "大沿遮阳帽", "tags": ["防晒"]},
                {"name": "快干围巾", "tags": ["防风"], "extra": "可当毯子"},
                {"name": "旅行腰包", "tags": ["防盗"]},
                {"name": "运动手环", "tags": ["记录步数"]},
            ],
        },
        "color_palettes": [
            {"name": "沙滩夕阳", "colors": ["沙米", "珊瑚橙", "海蓝"], "accent": "亮色鞋带"},
            {"name": "山地森林", "colors": ["橄榄绿", "岩灰", "奶白"], "accent": "荧光细节"},
            {"name": "城市中性色", "colors": ["深灰", "象牙", "黑"], "accent": "亮色帽子"},
        ],
    },
    "party": {
        "label": "聚会派对",
        "base_style_tags": ["夺目", "层次", "个性"],
        "notes": [
            "可选择亮片、金属或丝绒等具有舞台感的材质",
            "鞋履以稳定为主，便于在舞池或高台环境活动",
            "加入 statement 饰品，制造视觉焦点",
        ],
        "components": {
            "tops": [
                {"name": "亮片吊带", "materials": ["亮片面料"], "tags": ["高亮"], "temp": {"min": 18, "max": 32}},
                {"name": "金属质感衬衫", "materials": ["金属纱"], "tags": ["未来感"], "temp": {"min": 12, "max": 30}},
                {"name": "深V丝绒上衣", "materials": ["丝绒"], "tags": ["夜间"], "temp": {"min": 6, "max": 22}},
                {"name": "透视网纱上衣", "materials": ["网纱"], "tags": ["层次"], "temp": {"min": 16, "max": 30}},
                {"name": "亮片短款外套", "materials": ["亮片"], "tags": ["搭肩"], "temp": {"min": 12, "max": 26}},
            ],
            "bottoms": [
                {"name": "皮革迷你裙", "materials": ["皮革"], "tags": ["酷感"], "temp": {"min": 12, "max": 30}},
                {"name": "高腰亮片裤", "materials": ["亮片"], "tags": ["舞台"], "temp": {"min": 14, "max": 30}},
                {"name": "丝绒阔腿裤", "materials": ["丝绒"], "tags": ["高贵"], "temp": {"min": 4, "max": 22}},
                {"name": "亮面连衣裙", "materials": ["缎面"], "tags": ["一体"], "temp": {"min": 16, "max": 32}},
                {"name": "不对称裙裤", "materials": ["缎面"], "tags": ["设计感"], "temp": {"min": 12, "max": 30}},
            ],
            "outers": [
                {"name": "羽毛披肩", "materials": ["仿羽毛"], "tags": ["戏剧性"], "temp": {"min": 10, "max": 24}},
                {"name": "金属亮片披风", "materials": ["亮片"], "tags": ["极致"], "temp": {"min": 12, "max": 24}},
                {"name": "短款皮夹克", "materials": ["皮革"], "tags": ["酷感"], "temp": {"min": 6, "max": 26}},
            ],
            "shoes": [
                {"name": "防水台高跟鞋", "materials": ["皮革"], "tags": ["拉长"], "temp": {"min": 10, "max": 32}},
                {"name": "亮片短靴", "materials": ["亮片"], "tags": ["夜间"], "temp": {"min": 6, "max": 24}},
                {"name": "金属细带高跟", "materials": ["金属"], "tags": ["闪耀"], "temp": {"min": 12, "max": 32}},
                {"name": "厚底乐福", "materials": ["漆皮"], "tags": ["舞池"], "temp": {"min": 10, "max": 30}},
            ],
            "accessories": [
                {"name": "水晶流苏耳环", "tags": ["高光"]},
                {"name": "金属手臂链", "tags": ["摩登"]},
                {"name": "夸张戒指", "tags": ["焦点"]},
                {"name": "腰间链条", "tags": ["舞动"]},
                {"name": "亮片手拿包", "tags": ["闪耀"]},
            ],
        },
        "color_palettes": [
            {"name": "银河银光", "colors": ["银", "黑", "冷白"], "accent": "镜面饰品"},
            {"name": "极夜紫红", "colors": ["深紫", "酒红", "黑"], "accent": "金属腰链"},
            {"name": "镭射彩虹", "colors": ["镭射彩虹", "黑", "银灰"], "accent": "透明PVC"},
        ],
    },
    "fitness": {
        "label": "运动健身",
        "base_style_tags": ["功能性", "快干", "支撑"],
        "notes": [
            "选择快干、弹力面料，满足大幅度运动需求",
            "层次要便于脱穿，应对热身和冷却阶段",
            "根据运动类型选择鞋底支撑或缓震强度",
        ],
        "components": {
            "tops": [
                {"name": "高支撑运动内衣", "materials": ["弹力尼龙"], "tags": ["高强度"], "temp": {"min": 16, "max": 36}},
                {"name": "短款速干上衣", "materials": ["速干面料"], "tags": ["排汗"], "temp": {"min": 18, "max": 36}},
                {"name": "连帽运动外套", "materials": ["聚酯纤维"], "tags": ["保暖"], "temp": {"min": 4, "max": 24}},
                {"name": "无缝长袖T", "materials": ["无缝纺织"], "tags": ["贴合"], "temp": {"min": 10, "max": 28}},
                {"name": "透气背心", "materials": ["网布"], "tags": ["通风"], "temp": {"min": 20, "max": 36}},
            ],
            "bottoms": [
                {"name": "高腰健身裤", "materials": ["双面弹力"], "tags": ["收腹"], "temp": {"min": 12, "max": 34}},
                {"name": "骑行短裤", "materials": ["压缩面料"], "tags": ["训练"], "temp": {"min": 20, "max": 36}},
                {"name": "宽松运动短裤", "materials": ["快干面料"], "tags": ["跑步"], "temp": {"min": 22, "max": 38}},
                {"name": "拼色慢跑裤", "materials": ["聚酯"], "tags": ["潮流"], "temp": {"min": 8, "max": 28}},
            ],
            "outers": [
                {"name": "轻量风衣", "materials": ["防风"], "tags": ["户外"], "temp": {"min": 6, "max": 24}},
                {"name": "运动马甲", "materials": ["填充"], "tags": ["保暖"], "temp": {"min": 0, "max": 20}},
                {"name": "压缩卫衣", "materials": ["弹力棉"], "tags": ["热身"], "temp": {"min": 4, "max": 22}},
            ],
            "shoes": [
                {"name": "缓震跑鞋", "materials": ["EVA"], "tags": ["跑步"], "temp": {"min": -2, "max": 36}},
                {"name": "训练综合鞋", "materials": ["橡胶"], "tags": ["多功能"], "temp": {"min": 0, "max": 34}},
                {"name": "动感单车鞋", "materials": ["硬底"], "tags": ["骑行"], "temp": {"min": 8, "max": 32}},
                {"name": "瑜伽袜鞋", "materials": ["棉"], "tags": ["室内"], "temp": {"min": 16, "max": 32}},
            ],
            "accessories": [
                {"name": "智能运动手表", "tags": ["心率监测"]},
                {"name": "弹力护腕", "tags": ["保护"], "extra": "适合力量训练"},
                {"name": "吸汗发带", "tags": ["防汗滴"], "extra": "保持视线清晰"},
                {"name": "轻量运动包", "tags": ["收纳换洗衣物"]},
                {"name": "保冷水杯", "tags": ["补水"]},
            ],
        },
        "color_palettes": [
            {"name": "能量霓虹", "colors": ["霓虹绿", "炭灰", "黑"], "accent": "反光条纹"},
            {"name": "晨雾蓝调", "colors": ["雾蓝", "淡灰", "白"], "accent": "蓝色鞋带"},
            {"name": "夕阳橙调", "colors": ["橙红", "深紫", "黑"], "accent": "渐变配饰"},
        ],
    },
}
