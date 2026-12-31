# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "tqdm>=4.70.2",
# ]
# ///
import os
from pathlib import Path
from typing import Tuple
from tqdm import tqdm
from datetime import datetime, timezone

dir_path = "/Users/akeaswaran/Documents/Websites/akeaswaran.github.io/_posts/"
target_path = "/Users/akeaswaran/Documents/Websites/blog/src/content/posts"

def convert_head_matter(file_name: str, head_matter: list[str]) -> Tuple[list[str], str | None]:
    mod_date = datetime.fromtimestamp(os.path.getmtime(Path(dir_path) / file_name), tz=timezone.utc).isoformat()
    mod_time = mod_date.split('T')[1]
    pub_date = file_name[0:10] + 'T' + mod_time

    if not any(["description" in k for k in head_matter]):
        head_matter.insert(len(head_matter) - 2, f"description: ''")

    tags = set()
    title = [k.replace("title:", "") for k in head_matter if "title:" in k][0]
    if "Scions" in title:
        tags.add("FTRS")
        tags.add("Scions")

    if "College Football Coach" in title or "CFC" in title:
        tags.add("CFC")
        tags.add("iOS")
        tags.add("CFB")

    if "College Football Analytics" in title:
        tags.add("CFB Analytics")
        tags.add("CFB")

    if "Skinny Post" in title:
        tags.add("CFB Analytics")
        tags.add("CFB")

    if "NSKeyedArchiver" in title:
        tags.add("iOS")

    permalink = [k.replace("permalink: ", "") for k in head_matter if "permalink: " in k][0]
    new_permalink = None
    if not permalink.startswith("/"):
        new_permalink = None
        if "dirtysouthsoccer.com" in permalink:
            tags.add("DSS")
            head_matter.insert(len(head_matter) - 2, f"featured: true")

        if "fromtherumbleseat.com" in permalink:
            tags.add("FTRS")
            if "Analytics Week" in title:
                tags.add("CFB Analytics")
                head_matter.insert(len(head_matter) - 2, f"featured: true")
    
        if "americansocceranalysis.com" in permalink:
            tags.add("ASA")
            head_matter.insert(len(head_matter) - 2, f"featured: true")

        head_matter = [k.replace("permalink: ", "canonicalURL: ") for k in head_matter]
    else:
        new_permalink = permalink.replace("/", "") + ".md"

    if len(tags) > 0:
        print(f"Tags: {tags}")
        head_matter.insert(len(head_matter) - 2, "tags: [" + ",".join(list(map(lambda x: f'"{x}"', tags))) + "]")

    if any(["published: false" in k for k in head_matter]):
        head_matter.insert(len(head_matter) - 2, f"draft: true")

    head_matter.insert(len(head_matter) - 2, f"pubDatetime: {pub_date}")
    head_matter.insert(len(head_matter) - 2, f"modDatetime: {pub_date}")
    head_matter = [f"{k}\n" for k in head_matter]
    return head_matter, new_permalink

def convert_file(file_name: str):
    with open(Path(dir_path) / file_name, "r") as rp:
        line_str = ""
        head_matter = []
        while len([k for k in head_matter if k == "---"]) < 2:
            line_str = rp.readline()
            head_matter.append(line_str.strip())

    with open(Path(dir_path) / file_name) as fp:
        file_content = [
            line.replace("```obj_c", "```objc").replace("```objective_c", "```objc")
            for i, line in enumerate(fp)
            if i >= len(head_matter)
        ]

    new_head, new_permalink = convert_head_matter(file_name, head_matter)
    file_content = new_head + file_content

    # if new_permalink:
    #     with open(Path(target_path) / new_permalink, "w") as wp:
    #         wp.writelines(file_content)
    # else:
    #     with open(Path(target_path) / file_name, "w") as wp:
    #         wp.writelines(file_content)
    

for root, dirs, files in os.walk(dir_path):
    for file in tqdm(files): 
        if file.endswith('.md'):
            convert_file(file)