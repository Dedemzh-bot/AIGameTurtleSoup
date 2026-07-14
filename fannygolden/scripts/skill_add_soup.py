import json
import sys
from pathlib import Path

# 定位数据库文件路径
SCRIPT_DIR = Path(__file__).parent.resolve()
DATABASE_PATH = SCRIPT_DIR.parent / "references" / "soup_database.json"

def add_soup_from_file(file_path: str) -> str:
    """从临时文件中读取 JSON 并合并到数据库"""
    try:
        # 1. 以 UTF-8 格式读取 AI 生成的临时文件（彻底避开命令行乱码）
        target_file = Path(file_path)
        if not target_file.exists():
            return f"❌ 找不到临时文件: {file_path}"
            
        with open(target_file, 'r', encoding='utf-8') as f:
            raw_content = f.read().strip()
            
        # 清洗可能存在的 markdown 标签
        if raw_content.startswith("```"):
            raw_content = raw_content.strip("`").replace("json\n", "", 1)
            
        new_data = json.loads(raw_content)

        # 2. 加载原数据库
        if not DATABASE_PATH.exists():
            db = {"version": "1.0", "soups": {}}
        else:
            with open(DATABASE_PATH, "r", encoding="utf-8") as f:
                db = json.load(f)

        # 3. 合并数据
        if "soups" in new_data:
            db["soups"].update(new_data["soups"])
        else:
            db["soups"].update(new_data)

        # 4. 写回数据库
        with open(DATABASE_PATH, "w", encoding="utf-8") as f:
            json.dump(db, f, ensure_ascii=False, indent=2)
            
        return "🎉 注入成功！数据库已完美更新。"

    except json.JSONDecodeError as e:
        return f"❌ JSON 解析失败，请检查文件内容格式: {e}"
    except Exception as e:
        return f"❌ 注入失败: {str(e)}"

if __name__ == "__main__":
    # 接收 QClaw 传过来的文件路径参数
    if len(sys.argv) > 1:
        print(add_soup_from_file(sys.argv[1]))
    else:
        print("❌ 请提供临时 JSON 文件的绝对路径作为参数。")