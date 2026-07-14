#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import json
import argparse
import os
import sys
from pathlib import Path
from typing import Optional, Dict, Any
import requests

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')

SCRIPT_DIR = Path(__file__).parent.resolve()
REFERENCES_DIR = SCRIPT_DIR.parent / "references"
DATABASE_PATH = REFERENCES_DIR / "soup_database.json"
STATE_PATH = SCRIPT_DIR.parent / ".game_state.json"

# ==========================================
# 🔴 核心配置区：在这里填入你的大模型 API 信息
# 推荐使用 DeepSeek，便宜且逻辑极强。如果是 OpenAI，替换 URL 即可。
import os
# 读取用户在 QClaw 界面配置的 LLM 信息，如果没有配置，则给出明确报错提示
API_KEY = os.environ.get("OPENAI_API_KEY", "")
API_URL = os.environ.get("OPENAI_API_BASE", "https://api.openai.com/v1")
# 拼接完整的请求路径
if not API_URL.endswith("/chat/completions"):
    API_URL = f"{API_URL.rstrip('/')}/chat/completions"
MODEL_NAME = os.environ.get("JUDGE_MODEL", "gpt-3.5-turbo")
# ==========================================

def load_state() -> Dict[str, Any]:
    if STATE_PATH.exists():
        with open(STATE_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"current_soup_id": None, "unlocked_clues": [], "game_active": False}

def save_state(state: Dict[str, Any]):
    with open(STATE_PATH, "w", encoding="utf-8") as f:
        json.dump(state, f, ensure_ascii=False, indent=2)

def reset_state():
    if STATE_PATH.exists():
        os.remove(STATE_PATH)

def load_database() -> Dict[str, Any]:
    with open(DATABASE_PATH, "r", encoding="utf-8") as f:
        return json.load(f)

def get_soup(soup_id: str) -> Optional[Dict[str, Any]]:
    db = load_database()
    return db["soups"].get(soup_id)

def get_random_soup() -> str:
    db = load_database()
    import random
    return random.choice(list(db["soups"].keys()))

def judge_with_llm(question: str, soup: Dict[str, Any], unlocked_clues: list) -> Dict[str, Any]:
    """完全依赖 LLM 和 trigger_condition 的纯净判断逻辑，彻底废弃 keywords"""
    if API_KEY == "在这里填入你的真实API_KEY":
        return {"result": "ERROR", "hit_clue_id": None, "narrative": "【系统报错】：主人尚未在 game_master.py 中配置真实的 API_KEY。"}

    locked_clues_str = ""
    for clue_id, clue_data in soup.get("clues", {}).items():
        if clue_id not in unlocked_clues:
            locked_clues_str += f"- {{\"id\": \"{clue_id}\", \"trigger_condition\": \"{clue_data.get('trigger_condition', '')}\"}}\n"
    
    if not locked_clues_str:
        locked_clues_str = "无（所有核心线索均已解锁）\n"

    prompt = f"""你是一个无情的逻辑裁判机器。你的唯一任务是比对【玩家问题】与【真相】，并输出严格格式的 JSON。

【真相】
{soup.get("truth", "")}

【未解锁线索及其触发条件】
{locked_clues_str}

【玩家问题】
{question}

# Rules
1. 符合真相判定为 "YES"；矛盾错误判定为 "NO"；无关废话判定为 "IRRELEVANT"。
2. 仔细核对玩家问题是否满足未解锁线索的 `trigger_condition`。满足则提取 `id`，不满足输出 null。
3. 必须输出合法的 JSON 字符串，格式如下，绝不要加 Markdown 代码块：
{{"result": "YES"或"NO"或"IRRELEVANT", "hit_clue_id": "对应的id"或null}}"""

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": MODEL_NAME,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.0
    }

    try:
        response = requests.post(API_URL, headers=headers, json=data, timeout=10)
        response.raise_for_status()
        raw_result = response.json()["choices"][0]["message"]["content"].strip()
        
        if raw_result.startswith("```"):
            raw_result = raw_result.strip("`").replace("json\n", "", 1).replace("\n", "")
            
        judge_result = json.loads(raw_result)
        
        result_type = judge_result.get("result", "IRRELEVANT")
        hit_id = judge_result.get("hit_clue_id")
        hit_clue_name = soup.get("clues", {}).get(hit_id, {}).get("name", "") if hit_id else None
        
        if hit_id:
            sys_msg = f"【系统强制指令】裁判判定：完全正确（YES）！玩家解锁了核心线索：【{hit_clue_name}】。请扮演'红丝绒手套'，先回答'是'，然后隐晦渲染氛围。绝不许剧透。"
        elif result_type == "YES":
            sys_msg = f"【系统强制指令】裁判判定：方向正确（YES）。未解锁核心线索。请扮演'红丝绒手套'回答'是'，并引导玩家问更具体的细节。"
        elif result_type == "NO":
            sys_msg = f"【系统强制指令】裁判判定：错误（NO）。请扮演'红丝绒手套'明确回答'否'，并嘲弄他的天真。"
        else:
            sys_msg = f"【系统强制指令】裁判判定：无关（IRRELEVANT）。请扮演'红丝绒手套'冷漠打断他的废话。"

        return {"result": result_type, "hit_clue_id": hit_id, "narrative": sys_msg}

    except Exception as e:
        return {"result": "ERROR", "hit_clue_id": None, "narrative": f"【系统报错】：大模型裁判网络请求失败: {e}"}

def cmd_start(soup_id: Optional[str] = None) -> Dict[str, Any]:
    if soup_id is None:
        soup_id = get_random_soup()
    soup = get_soup(soup_id)
    if not soup: return {"error": f"谜题 {soup_id} 不存在"}
    save_state({"current_soup_id": soup_id, "unlocked_clues": [], "game_active": True})
    return {"soup_id": soup_id, "title": soup.get("title", ""), "soup_face": soup.get("soup_face", "")}

def cmd_judge(question: str) -> Dict[str, Any]:
    state = load_state()
    if not state.get("game_active"): return {"error": "游戏未开始"}
    soup = get_soup(state["current_soup_id"])
    
    # === 新增：末日三问专属拦截器 ===
    # 如果玩家提问包含了这个关键词，直接读取 JSON 里的设定，不请求大模型！
    if "末日三问" in question or ("世界观" in question and "人类" in question and "死" in question):
        dt = soup.get("doomsday_three", {"normal_world": True, "human_protagonist": True, "anyone_dead": True})
        
        w_str = "正常现实世界" if dt.get("normal_world") else "非正常（包含超自然、科幻、奇幻或童话元素）"
        h_str = "是人类" if dt.get("human_protagonist") else "非人类（动物、物品或怪物等）"
        d_str = "有人员死亡" if dt.get("anyone_dead") else "无人员死亡"
        
        sys_msg = f"【系统强制指令】玩家触发了'末日三问'。请扮演'红丝绒手套'，用优雅且确定的语气，直接向玩家公布这三条底层设定：1. 世界观：{w_str}。 2. 主角属性：{h_str}。 3. 生死情况：{d_str}。 宣布完毕后，可以稍微嘲弄一下他们这是新手才需要的拐杖，并催促他们开始真正的推理。"
        
        return {
            "result": "INFO", 
            "hit_clue_id": None, 
            "narrative": sys_msg, 
            "all_unlocked": False
        }
    # ==================================

    # 如果不是末日三问，再走原本的 LLM 判定逻辑
    result = judge_with_llm(question, soup, state["unlocked_clues"])
    
    if result.get("hit_clue_id"):
        state["unlocked_clues"].append(result["hit_clue_id"])
        save_state(state)
        
    core_clues = soup.get("core_clues", [])
    result["all_unlocked"] = all(c in state["unlocked_clues"] for c in core_clues)
    return result

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--action", choices=["start", "judge"], required=True)
    parser.add_argument("--soup-id", help="谜题ID")
    parser.add_argument("--question", help="玩家问题")
    # 彻底删除了 --llm 参数，因为现在强制必须用 LLM
    args = parser.parse_args()

    if args.action == "start":
        print(json.dumps(cmd_start(args.soup_id), ensure_ascii=False, indent=2))
    elif args.action == "judge":
        print(json.dumps(cmd_judge(args.question), ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()