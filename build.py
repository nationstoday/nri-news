# -*- coding: utf-8 -*-
"""
NRI.news Unified Build Orchestrator
Runs all three production builders in sequence and validates their outputs:
1. build_nri_index.py   -> index.html
2. build_nri_article.py -> article.html
3. build_nri_admin.py   -> admin.html

Usage:
    python build.py            # Standard build (generates index.html, article.html, admin.html)
    python build.py --verify   # Builds to temp_output/ and validates against current HTML files
"""

import sys
import os
import subprocess
import filecmp
import shutil
import time

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

BUILDERS = [
    {
        "name": "Index Portal",
        "script": os.path.join(BASE_DIR, "build_nri_index.py"),
        "output": "index.html",
        "env_var": "OUTPUT_INDEX_HTML"
    },
    {
        "name": "Article Reader",
        "script": os.path.join(BASE_DIR, "build_nri_article.py"),
        "output": "article.html",
        "env_var": "OUTPUT_ARTICLE_HTML"
    },
    {
        "name": "Admin Newsroom CMS",
        "script": os.path.join(BASE_DIR, "build_nri_admin.py"),
        "output": "admin.html",
        "env_var": "OUTPUT_ADMIN_HTML"
    }
]

def run_builder(builder, output_path=None):
    script_path = builder["script"]
    if not os.path.exists(script_path):
        print(f"❌ Error: Builder script not found: {script_path}")
        return False, f"Missing script: {script_path}"

    env = os.environ.copy()
    if output_path:
        env[builder["env_var"]] = output_path

    start_time = time.time()
    result = subprocess.run(
        [sys.executable, script_path],
        cwd=BASE_DIR,
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8"
    )
    elapsed = time.time() - start_time

    if result.returncode != 0:
        print(f"❌ Failed: {builder['name']} ({script_path}) exited with code {result.returncode}")
        if result.stderr:
            print("   Stderr:", result.stderr.strip())
        if result.stdout:
            print("   Stdout:", result.stdout.strip())
        return False, result.stderr or result.stdout

    target_file = output_path if output_path else os.path.join(BASE_DIR, builder["output"])
    if os.path.exists(target_file):
        size = os.path.getsize(target_file)
        print(f"✅ {builder['name']}: successfully generated {os.path.basename(target_file)} ({size:,} bytes) in {elapsed:.2f}s")
        return True, target_file
    else:
        print(f"❌ Output file not created: {target_file}")
        return False, f"File not found: {target_file}"

def verify_build():
    print("=" * 70)
    print("NRI.news Build Verification: Running non-destructive verification build")
    print("=" * 70)

    temp_dir = os.path.join(BASE_DIR, "temp_output")
    os.makedirs(temp_dir, exist_ok=True)

    all_passed = True
    differences = []

    for b in BUILDERS:
        temp_target = os.path.join(temp_dir, b["output"])
        existing_target = os.path.join(BASE_DIR, b["output"])

        success, result = run_builder(b, temp_target)
        if not success:
            all_passed = False
            continue

        # Compare with existing file
        if not os.path.exists(existing_target):
            print(f"   Notice: No existing file found at {existing_target} to compare against.")
            continue

        existing_size = os.path.getsize(existing_target)
        new_size = os.path.getsize(temp_target)

        # Normalize line endings comparison
        with open(existing_target, 'r', encoding='utf-8') as f1, open(temp_target, 'r', encoding='utf-8') as f2:
            existing_content = f1.read().replace('\r\n', '\n')
            new_content = f2.read().replace('\r\n', '\n')

        if existing_content == new_content:
            print(f"   ✨ Match: {b['output']} is 100% identical to existing file (Normalized: {len(new_content):,} chars)")
        else:
            diff_chars = abs(len(new_content) - len(existing_content))
            print(f"   ⚠️ Difference detected in {b['output']}: Existing ({existing_size:,} bytes) vs Generated ({new_size:,} bytes). Diff: ~{diff_chars} chars.")
            differences.append({
                "file": b["output"],
                "existing_size": existing_size,
                "new_size": new_size,
                "char_diff": diff_chars
            })

    if os.path.exists(temp_dir):
        shutil.rmtree(temp_dir, ignore_errors=True)

    print("=" * 70)
    if all_passed and not differences:
        print("🎉 Verification SUCCESS: All build scripts ran without errors and generated 100% identical outputs.")
        return 0
    elif all_passed:
        print(f"ℹ️ Verification COMPLETED: Builds succeeded with {len(differences)} file difference(s) noted.")
        return 0
    else:
        print("❌ Verification FAILED: One or more builders encountered errors.")
        return 1

def standard_build():
    print("=" * 70)
    print("NRI.news Production Build Orchestrator")
    print("=" * 70)
    all_passed = True
    for b in BUILDERS:
        success, _ = run_builder(b)
        if not success:
            all_passed = False
            break

    print("=" * 70)
    if all_passed:
        print("🎉 All 3 NRI.news pages generated successfully.")
        return 0
    else:
        print("❌ Build stopped due to errors.")
        return 1

if __name__ == "__main__":
    if "--verify" in sys.argv or "--check" in sys.argv:
        sys.exit(verify_build())
    else:
        sys.exit(standard_build())
