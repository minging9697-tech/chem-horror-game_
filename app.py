import streamlit as st
import random
import time

# =========================
# 基本設定
# =========================

st.set_page_config(
    page_title="八號化學館",
    layout="centered"
    
)


# =========================
# Session State
# =========================
if "ending_step" not in st.session_state:
    st.session_state.ending_step = 0
if "catalog_mode" not in st.session_state:
    st.session_state.catalog_mode = False
if "direction_reset" not in st.session_state:
    st.session_state.direction_reset = 0
if "story_step" not in st.session_state:
    st.session_state.story_step = 0
if "help_mode" not in st.session_state:
    st.session_state.help_mode = False
if "assets_loaded" not in st.session_state:
    st.session_state.assets_loaded = False
if "current_direction" not in st.session_state:
    st.session_state.current_direction = "front"


if "count" not in st.session_state:
    st.session_state.count = 0
if "show_level" not in st.session_state:
    st.session_state.show_level = True

if "current_config" not in st.session_state:
    st.session_state.current_config = None
if "selected_cover" not in st.session_state:

    st.session_state.selected_cover = random.choice(
        [
            "cover",
            "cover1"
        ]
    )

# =========================
# 圖片資料
# =========================
DIRECTION_IMAGES = {
    # ===== 特殊事件 7 =====

    "front_7":
    "https://github.com/minging9697-tech/-/blob/main/28027.jpg?raw=true",

    "right_7":
    "https://github.com/minging9697-tech/-/blob/main/28028.jpg?raw=true",

    "back_7":
    "https://github.com/minging9697-tech/-/blob/main/28029.jpg?raw=true",

    "left_7":
    "https://github.com/minging9697-tech/-/blob/main/28030.jpg?raw=true",

# ===== 特殊事件 8 =====

    "front_8":
    "https://github.com/minging9697-tech/-/blob/main/51214.jpg?raw=true",

    "right_8":
    "https://github.com/minging9697-tech/-/blob/main/51215.jpg?raw=true",

    "left_8":
    "https://github.com/minging9697-tech/-/blob/main/51216.jpg?raw=true",

    "back_8":
    "https://github.com/minging9697-tech/-/blob/main/51217.jpg?raw=true",

    "front_original":
    "https://github.com/minging9697-tech/-/raw/main/front_0_end.jpg?raw=true",

    "front_1":
    "https://github.com/minging9697-tech/-/raw/main/front_1.jpg?raw=true",

    "front_2":
    "https://github.com/minging9697-tech/-/raw/main/front_2.jpg?raw=true",

    "front_3":
    "https://github.com/minging9697-tech/-/raw/main/front_3.jpg?raw=true",

    "front_4":
    "https://github.com/minging9697-tech/-/raw/main/front_4.jpg?raw=true",

    "front_5":
    "https://github.com/minging9697-tech/-/raw/main/front_5.jpg?raw=true",

    "front_6":
    "https://github.com/minging9697-tech/-/raw/main/front_6.jpg?raw=true",

    "back_original":
    "https://github.com/minging9697-tech/-/raw/main/back_0_end.jpg?raw=true",

    "back_1":
    "https://github.com/minging9697-tech/-/raw/main/back_1.jpg?raw=true",
    "back_2":
    "https://github.com/minging9697-tech/-/raw/main/back_2.jpg?raw=true",


    "back_3":
    "https://github.com/minging9697-tech/-/raw/main/back_3.jpg?raw=true",

    "back_4":
    "https://github.com/minging9697-tech/-/raw/main/back_4.jpg?raw=true",

    "back_5":
    "https://github.com/minging9697-tech/-/raw/main/back_5_2.jpg?raw=true",
    "back_6":
    "https://github.com/minging9697-tech/-/raw/main/back_6.jpg?raw=true",

    "right_original":
    "https://github.com/minging9697-tech/-/raw/main/right_0-end.jpg?raw=true",

    "right_1":
    "https://github.com/minging9697-tech/-/raw/main/right_1.jpg?raw=true",

    "right_2":
    "https://github.com/minging9697-tech/-/raw/main/right_2.jpg?raw=true",

    "right_3":
    "https://github.com/minging9697-tech/-/raw/main/right_3.jpg?raw=true",

    "right_4":
    "https://github.com/minging9697-tech/-/raw/main/right_4.jpg?raw=true",

    "right_5":
    "https://github.com/minging9697-tech/-/raw/main/right_5.jpg?raw=true",

    "right_6":
    "https://github.com/minging9697-tech/-/raw/main/right_6.jpg?raw=true",

    "left_original":
    "https://github.com/minging9697-tech/-/blob/main/left_0-end.jpg?raw=true",

    "left_1":
    "https://github.com/minging9697-tech/-/raw/main/left_1.jpg?raw=true",

    "left_2":
    "https://github.com/minging9697-tech/-/raw/main/left_2.jpg?raw=true",

    "left_3":
    "https://github.com/minging9697-tech/-/raw/main/left_3.jpg?raw=true",

    "left_4":
    "https://github.com/minging9697-tech/-/raw/main/left_4.jpg?raw=true",
    "left_5":
    "https://github.com/minging9697-tech/-/blob/main/left_5.jpg?raw=true",
    "left_6":
    "https://github.com/minging9697-tech/-/blob/main/left_6.jpg?raw=true",
}


IMAGE_PATHS = {

    # 封面
    "cover":
    "https://github.com/minging9697-tech/-/blob/main/Designer.png?raw=true",
    'cover1':
    'https://github.com/minging9697-tech/-/blob/main/Designer1.png?raw=true',
    # 劇情圖片
    "dorm_outside":
    "https://github.com/minging9697-tech/-/blob/main/51205.jpg?raw=true",

    "dorm_inside":
    "https://github.com/minging9697-tech/-/blob/main/51206.jpg?raw=true",

    "on_the_road":
    "https://github.com/minging9697-tech/-/blob/main/on_the_road.jpg?raw=true",

    "chem_night":
    "https://github.com/minging9697-tech/-/blob/main/51207.jpg?raw=true",

    "white_light":
    "https://github.com/minging9697-tech/-/blob/main/5d1cd8a2-470e--7465e3fafa7b.png?raw=true",

    "chem_day":
    "https://github.com/minging9697-tech/-/blob/main/IMG20261125212846.jpg?raw=true",

    "second_floor":
    "https://github.com/minging9697-tech/-/blob/main/second_floor.jpg?raw=true",

    "cabinet":
    "https://github.com/minging9697-tech/-/blob/main/cabinet.jpg?raw=true",

    "bed":
    "https://github.com/minging9697-tech/-/blob/main/bed.jpg?raw=true",

    # 關卡圖片
    "image_0":
    "https://github.com/minging9697-tech/-/raw/main/0.jpg?raw=true",
    'catalog':
    'https://github.com/minging9697-tech/-/blob/main/colab.jpg?raw=true',

    "image_1":
    "https://github.com/minging9697-tech/-/raw/main/1.jpg?raw=true",

    "image_2":
    "https://github.com/minging9697-tech/-/raw/main/2.jpg?raw=true",

    "image_3":
    "https://github.com/minging9697-tech/-/raw/main/3.jpg?raw=true",

    "image_4":
    "https://github.com/minging9697-tech/-/raw/main/4.jpg?raw=true",

    "image_5":
    "https://github.com/minging9697-tech/-/raw/main/5.jpg?raw=true",

    "image_6":
    "https://github.com/minging9697-tech/-/raw/main/6.jpg?raw=true",

    "image_7":
    "https://github.com/minging9697-tech/-/raw/main/7.jpg?raw=true",

    "image_8":
    "https://github.com/minging9697-tech/-/raw/main/8.jpg?raw=true",
}
CATALOG_DATA = {

    # back

    "back_1": "門口那個是什麼",
    "back_2": "路上是不是有個人影",
    "back_3": "咦阿",
    "back_4": "牆壁上字是不是少了一個",
    "back_5": "老老老老老老師，你好啊",
    "back_6": "消防栓鑽出的那是什麼",

    # right

    "right_1": "滅火器好像少一個了",
    "right_2": "你怎麼去樓梯上了",
    "right_3": "那凹槽那是無頭人嗎",
    "right_4": "拉瓦錫還是炤華老師",
    "right_5": "監視器開眼了???",
    "right_6": "地瓜大王，請原諒我",

    # left

    "left_1": "我是不是不用去二樓了",
    "left_2": "門把呢？這門不開了嗎",
    "left_3": "這次應該是叫警察了",
    "left_4": "ㄟ不是我還沒遲交阿",
    "left_5": "結...結報地獄",
    "left_6": "你...不躲了嗎",

    # front

    "front_1": "104的門縫是什麼在看我",
    "front_2": "我是要叫救護車還是警察",
    "front_3": "門外那個需要幫你開門嗎",
    "front_4": "飲水機呢",
    "front_5": "路標這不對吧",
    "front_6": "你誰啊你滾開阿",


}

# =========================
# 工具函數
# =========================


def create_round():
    

    # 第0關固定原圖

    if st.session_state.count == 0:
        st.session_state.modified_direction = "all_original"
        st.session_state.modified_index = 0
        return

    rand = random.random()


    # =====================
    # 特殊事件 7
    # =====================

    if rand < 0.015:
        st.session_state.modified_direction = "all_group_7"
        st.session_state.modified_index = 7

        return

    # =====================
    # 特殊事件 8
    # =====================
    elif rand < 0.030:
        
        st.session_state.modified_direction = "all_group_8"
        st.session_state.modified_index = 8
        return

    # =====================
    # 正常關卡
    # =====================

    elif rand < 0.180:

        st.session_state.modified_direction = "all_original"
        st.session_state.modified_index = 0
    else:

        directions = [
            "front",
            "back",
            "left",
            "right"
        ]

        st.session_state.modified_direction = random.choice(
            directions
        )

        st.session_state.modified_index = random.randint(
            1,
            6
        )

def show_image(key):

    if key in IMAGE_PATHS:
        st.image(
            IMAGE_PATHS[key],
            use_container_width=True
        )


def next_story():

    st.session_state.story_step += 1
    st.rerun()


# =========================
# 標題
# =========================
# =====================
# 圖鑑模式
# =====================
st.title("八號化學館")
with st.sidebar:

    st.header("功能選單")
    if st.button("🎮 回到遊戲"):

        st.session_state.catalog_mode = False
        st.session_state.help_mode = False

        st.rerun()
if st.session_state.help_mode:

    st.title("📖 玩法介紹")

    st.markdown("""
### 遊戲簡介

每一關都可能出現異常，也可能完全正常，
請透過切換視角觀察環境，判斷是否有異常發生。

---

### 🎮 操作方式

1. 使用上方按鈕切換方向
   - front（前）
   - back（後）
   - left（左）
   - right（右）
2. 觀察畫面
3. 判斷：
   - Y = 有異常
   - N = 沒有異常
4. 按下提交答案

### 👁 特殊事件

遊戲中存在極低機率出現的隱藏事件。
部分異常無法在圖鑑中查看。

祝你好運。
""")

    if st.button("返回"):

        st.session_state.help_mode = False

        st.rerun()

    st.stop()

if st.session_state.catalog_mode:

    st.title("📚 異常圖鑑")

    direction = st.selectbox(
        "方向",
        ["front", "back", "left", "right"]
    )

    options = sorted([
        key
        for key in CATALOG_DATA.keys()
        if key.startswith(direction)
    ])

    selected = st.radio(
        "異常",
        options
    )

    st.image(
        DIRECTION_IMAGES[selected],
        use_container_width=True
    )

    st.info(
        CATALOG_DATA[selected]
    )

    st.stop()


# =========================
# 劇情流程
# =========================

step = st.session_state.story_step

# 封面
if step == 0:

    show_image(
        st.session_state.selected_cover
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        if st.button(
            "▶ 開始遊戲",
            use_container_width=True
        ):
                if st.button("開始遊戲"):

            progress_text = st.empty()
            progress_bar = st.progress(0)

            for i in range(101):

                progress_bar.progress(i)

                progress_text.text(
                    "正在進入化學館..."
                )

                time.sleep(0.01)

            progress_bar.empty()

            progress_text.empty()

            next_story()

    with col2:

        if st.button(
            "📚 異常圖鑑",
            use_container_width=True
        ):

            st.session_state.catalog_mode = True

            st.rerun()

    with col3:

        if st.button(
            "📖 玩法介紹",
            use_container_width=True
        ):

            st.session_state.help_mode = True

            st.rerun()


        

# 宿舍外
elif step == 1:

    show_image("dorm_outside")

    st.write(
        "你：「早八連八真的好累，總算可以回宿舍休息了。」"
    )

    if st.button("開門"):
        next_story()

# 宿舍內
elif step == 2:

    show_image("dorm_inside")

    st.write(
        "你：「ㄟ幹我預報忘記交了。截止時間是今天啊...」"
    )

    if st.button("前往化學館"):
        next_story()

# 路上
elif step == 3:

    show_image("on_the_road")

    st.write(
        "你：「為什麼化學館這麼遠啊，好累。」"
    )

    if st.button("繼續"):
        next_story()

# 化學館夜晚
elif step == 4:

    show_image("chem_night")

    st.write(
        "你：「咦，今天好冷，趕快交完回去睡覺。」"
    )

    if st.button("繼續"):
        next_story()

# 白光事件
elif step == 5:

    show_image("white_light")

    st.write(
        "你：「好亮，發生了什麼。」"
    )

    st.info(
        "迷之聲：「孩子你可曾聽過深夜的化學館會發生什麼嗎。」"
    )

    if st.button("繼續"):
        next_story()

# 回到化學館
elif step == 6:

    if not st.session_state.game_mode:

        show_image("chem_night")

        st.write(
            "你：「誰在說話？好像沒什麼不一樣啊，趕快進去吧。」"
        )

        if st.button("進入化學館"):
            st.session_state.game_mode = True
            st.session_state.show_level = True
            st.rerun()

# ==========================================
# 遊戲初始化
# ==========================================

if "game_mode" not in st.session_state:
    st.session_state.game_mode = False

if "count" not in st.session_state:
    st.session_state.count = 0

if "modified_direction" not in st.session_state:
    st.session_state.modified_direction = None

if "modified_index" not in st.session_state:
    st.session_state.modified_index = None


# ==========================================
# 異常圖片
# ==========================================



# ==========================================
# 產生題目
# ==========================================

    # 顯示名稱




# ==========================================
# 遊戲主體
# ==========================================

if st.session_state.game_mode:

    # =====================
    # 通關結局
    # =====================

    if st.session_state.count >= 9:

        # 第一次進入結局時初始化
        if "ending_step" not in st.session_state:
            st.session_state.ending_step = 0

        # 第一幕：化學館外
        if st.session_state.ending_step == 0:

            st.image(
                IMAGE_PATHS["chem_day"],
                use_container_width=True
            )

            st.write(
                "你：「呼，總算走出來了。」"
            )

            if st.button("繼續", key="ending1"):

                st.session_state.ending_step = 1
                st.rerun()

        # 第二幕：二樓
        elif st.session_state.ending_step == 1:

            st.image(
                IMAGE_PATHS["second_floor"],
                use_container_width=True
            )

            st.write(
                "你：「這化學館真的怪怪的。」"
            )

            st.write(
                "你：「明天去問問學長姐關於化學館的傳說吧。」"
            )

            if st.button("繼續", key="ending2"):

                st.session_state.ending_step = 2
                st.rerun()

        # 第三幕：預報櫃
        elif st.session_state.ending_step == 2:

            st.image(
                IMAGE_PATHS["cabinet"],
                use_container_width=True
            )

            st.write(
                "你：「總算成功交出預報。」"
            )

            st.write(
                "你：「可以回宿舍好好睡覺了。」"
            )

            if st.button("繼續", key="ending3"):

                st.session_state.ending_step = 3
                st.rerun()

        # 第四幕：床上
        elif st.session_state.ending_step == 3:

            st.image(
                IMAGE_PATHS["bed"],
                use_container_width=True
            )

            st.success(
                "你：「晚安世界，該睡了。」"
            )

            # 重新開始遊戲
            if st.button("重新開始遊戲", key="restart"):
                
                st.session_state.story_step = 0
                st.session_state.count = 0
                st.session_state.current_direction = "front"

                st.session_state.selected_cover = random.choice(
                    [
                        "cover",
                        "cover1"
                    ]
                )

                st.session_state.show_level = True
                st.session_state.game_mode = False
 
                st.session_state.modified_direction = None
                st.session_state.modified_index = None

                st.session_state.ending_step = 0

                st.rerun()

        # 結局結束，不再執行下面的遊戲內容
        st.stop()

    # =====================
    # 關卡圖片
    # =====================

    if st.session_state.show_level:

        current_level = min(
            st.session_state.count,
            8
        )

        st.image(
            IMAGE_PATHS[f"image_{current_level}"],
            use_container_width=True
        )

        if st.button("繼續"):

            st.session_state.show_level = False

            create_round()

            st.rerun()

        st.stop()

    # =====================
    # 尋找異常
    # =====================

    display_level = min(
            st.session_state.count,
            8
    )

    st.markdown(
        f"###  第{display_level}關"
    )
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        if st.button("⬆ 前方"):
            st.session_state.current_direction = "front"

    with col2:
        if st.button("⬇ 後方"):
            st.session_state.current_direction = "back"

    with col3:
        if st.button("⬅ 左方"):
            st.session_state.current_direction = "left"

    with col4:
        if st.button("➡ 右方"):
            st.session_state.current_direction = "right"

    direction = st.session_state.current_direction
    

    real_direction = st.session_state.modified_direction
    real_index = st.session_state.modified_index
    image_key = f"{direction}_original"

    # =====================
    # 全正常
    # =====================

    if real_direction == "all_original":

        image_key = f"{direction}_original"

    # =====================
    # 特殊事件 7
    # =====================

    elif real_direction == "all_group_7":

        image_key = f"{direction}_7"

    # =====================
    # 特殊事件 8
    # =====================

    elif real_direction == "all_group_8":

        image_key = f"{direction}_8"

    # =====================
    # 單方向異常
    # =====================

    elif real_direction == direction:

        test_key = f"{direction}_{real_index}"

        if test_key in DIRECTION_IMAGES:

            image_key = test_key

    # 顯示圖片
    st.image(
        DIRECTION_IMAGES[image_key],
        use_container_width=True
    )

    # =====================
    # 玩家回答
    # =====================

    answer = st.radio(
        "是否有異常？",
        [
            "Y",
            "N"
        ]
    )

    # =====================
    # 提交答案
    # =====================

    if st.button("提交答案"):

        anomaly_exists = (
            st.session_state.modified_direction
            != "all_original"
        )

        is_correct = False

        # 有異常，回答 Y
        if anomaly_exists and answer == "Y":

            is_correct = True

        # 沒有異常，回答 N
        if (not anomaly_exists) and answer == "N":

            is_correct = True

        # =====================
        # 答對
        # =====================

        if is_correct:

            st.success("答對了")

            st.session_state.count += 1

            st.session_state.show_level = True

            st.session_state.direction_reset += 1
            st.session_state.current_direction = "front"

        # =====================
        # 答錯
        # =====================

        else:
            

            st.error("答錯，重新開始")

            st.session_state.count = 0

            st.session_state.show_level = True

            st.session_state.direction_reset += 1
            st.session_state.current_direction = "front"

            
            # 清除上一輪的結局進度
            st.session_state.ending_step = 0

        st.rerun()
