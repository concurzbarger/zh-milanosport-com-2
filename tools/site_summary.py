import json
import sys

SITE_DATA = {
    "title": "米兰体育",
    "domain": "zh-milanosport.com",
    "url": "https://zh-milanosport.com",
    "keywords": ["米兰体育app", "体育赛事", "在线娱乐", "赛事直播"],
    "tags": ["体育", "娱乐", "直播", "移动应用"],
    "description": "米兰体育是一个专注于体育赛事直播与娱乐的综合平台，提供丰富的赛事内容与互动体验。"
}

def load_site_data():
    return SITE_DATA

def format_keywords(keywords_list):
    return " | ".join(keywords_list)

def format_tags(tags_list):
    return ", ".join(tags_list)

def generate_summary(data):
    summary_lines = []
    summary_lines.append("=" * 50)
    summary_lines.append(f"站点名称: {data['title']}")
    summary_lines.append(f"域名: {data['domain']}")
    summary_lines.append(f"访问地址: {data['url']}")
    summary_lines.append(f"核心关键词: {format_keywords(data['keywords'])}")
    summary_lines.append(f"标签: {format_tags(data['tags'])}")
    summary_lines.append(f"简短说明: {data['description']}")
    summary_lines.append("=" * 50)
    return "\n".join(summary_lines)

def generate_structured_dict(data):
    return {
        "site_name": data["title"],
        "domain": data["domain"],
        "url": data["url"],
        "keywords": data["keywords"],
        "tags": data["tags"],
        "description": data["description"]
    }

def export_to_json(data, filepath=None):
    structured = generate_structured_dict(data)
    json_str = json.dumps(structured, ensure_ascii=False, indent=2)
    if filepath:
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(json_str)
        return f"JSON 已导出至: {filepath}"
    return json_str

def main():
    site = load_site_data()
    summary = generate_summary(site)
    print(summary)
    print("\n结构化摘要 (JSON 格式):")
    print(export_to_json(site))
    if len(sys.argv) > 1:
        output_path = sys.argv[1]
        result = export_to_json(site, output_path)
        print(f"\n{result}")

if __name__ == "__main__":
    main()