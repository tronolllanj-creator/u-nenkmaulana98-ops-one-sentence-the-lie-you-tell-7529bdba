import os

TEXT = "If I drink this bitter dregs coffee while standing barefoot on the cold tile, the day will somehow start to make sense."

def main():
    # Prepare content with a single newline
    content = ''.join([TEXT, chr(10)])
    
    # Validate content per rules
    if not (1 <= len(content) <= 240 and content.strip()):
        raise ValueError("Invalid content length or empty strip")
    
    # Determine output directory
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    
    # Write to primary output path
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    # Best-effort write to /output if different
    if out_dir != "/output":
        try:
            os.makedirs("/output", exist_ok=True)
            with open("/output/entry.txt", "w", encoding="utf-8") as f:
                f.write(content)
        except Exception:
            pass
            
    # Print output path and character count
    print(f"{out_path} {len(content)}")

if __name__ == "__main__":
    main()
