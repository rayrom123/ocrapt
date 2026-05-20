#!/usr/bin/env python3
"""
OCR-APT Automated Setup Script
Developed for cross-platform support (Windows, Linux, macOS).
Handles downloading, extracting dataset/GraphDB zip archives, and configures system settings.
"""

import os
import sys
import urllib.request
import tarfile
import json
import time

# Enable ANSI escape sequences on Windows
os.system('')

# Colors for terminal styling
C_CYAN = '\033[1;36m'
C_GREEN = '\033[1;32m'
C_YELLOW = '\033[1;33m'
C_RED = '\033[1;31m'
C_RESET = '\033[0m'
C_BOLD = '\033[1m'

ZENODO_FILES = {
    '1': {
        'id': 'dataset',
        'name': 'dataset.tar.xz',
        'url': 'https://zenodo.org/api/records/17254415/files/dataset.tar.xz/content',
        'desc': 'OCR-APT Evaluation Datasets & pre-trained models (Highly Recommended)',
        'target_dir': '.'
    },
    '2': {
        'id': 'graphdb_repos',
        'name': 'GraphDB_repositories.tar.xz',
        'url': 'https://zenodo.org/api/records/17254415/files/GraphDB_repositories.tar.xz/content',
        'desc': 'Preconfigured GraphDB repositories (Recommended for quick GraphDB setup)',
        'target_dir': 'GraphDB_repositories'
    },
    '3': {
        'id': 'loading_files',
        'name': 'loading_files.tar.xz',
        'url': 'https://zenodo.org/api/records/17254415/files/loading_files.tar.xz/content',
        'desc': 'Raw RDF Turtle (.ttl) loading files (Optional, for manual GraphDB setup)',
        'target_dir': 'GraphDB_loading_files'
    }
}

def print_banner():
    banner = f"""
{C_CYAN}========================================================================
    ____   ______ ____          ___     ____  ______
   / __ \ / ____// __ \        /   |   / __ \/_  __/
  / / / // /    / /_/ /______ / /| |  / /_/ / / /   
 / /_/ // /___ / _, _//_____// ___ | / ____/ / /    
 \____/ \____//_/ |_|       /_/  |_|/_/     /_/     
                                                    
             Automated Setup & Dependency Downloader
========================================================================{C_RESET}
"""
    print(banner)

def download_file(url, filepath):
    print(f"\n{C_CYAN}Starting download: {C_BOLD}{os.path.basename(filepath)}{C_RESET}")
    # Custom User-Agent to prevent Zenodo blocking python-urllib requests
    req = urllib.request.Request(
        url,
        headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'}
    )
    
    try:
        with urllib.request.urlopen(req) as response, open(filepath, 'wb') as out_file:
            total_size = int(response.info().get('Content-Length', 0))
            downloaded = 0
            chunk_size = 1024 * 256 # 256KB chunks
            start_time = time.time()
            
            while True:
                chunk = response.read(chunk_size)
                if not chunk:
                    break
                out_file.write(chunk)
                downloaded += len(chunk)
                
                # Calculate progress and download metrics
                duration = time.time() - start_time
                speed = int(downloaded / (1024 * duration)) if duration > 0 else 0
                percent = min(int(downloaded * 100 / total_size), 100) if total_size > 0 else 0
                
                bar_length = 30
                filled_len = int(round(bar_length * percent / 100))
                bar = '=' * filled_len + '-' * (bar_length - filled_len)
                
                sys.stdout.write(f"\rDownloading: [{bar}] {percent}% | {downloaded / (1024*1024):.1f}MB / {total_size / (1024*1024):.1f}MB | {speed} KB/s | {duration:.1f}s")
                sys.stdout.flush()
            print()
            print(f"{C_GREEN}[✔] Downloaded {os.path.basename(filepath)} successfully!{C_RESET}")
            return True
    except Exception as e:
        print(f"\n{C_RED}[✘] Error downloading {os.path.basename(filepath)}: {e}{C_RESET}")
        return False

def extract_file(filepath, target_dir):
    print(f"\n{C_CYAN}Extracting {os.path.basename(filepath)} to {target_dir}...{C_RESET}")
    os.makedirs(target_dir, exist_ok=True)
    start_time = time.time()
    
    try:
        # Native Python LZMA tarfile extraction
        with tarfile.open(filepath, 'r:xz') as tar:
            members = tar.getmembers()
            total_files = len(members)
            print(f"Archive contains {total_files} files/folders. Starting extraction...")
            for i, member in enumerate(members):
                tar.extract(member, path=target_dir)
                percent = int((i + 1) * 100 / total_files)
                sys.stdout.write(f"\rExtracting: [{percent}%] {i+1}/{total_files} files extracted")
                sys.stdout.flush()
        print(f"\n{C_GREEN}[✔] Extracted successfully in {time.time() - start_time:.1f}s!{C_RESET}")
        return True
    except Exception as e:
        print(f"\n{C_YELLOW}Python native lzma/tarfile failed or not available ({e}). Trying system command 'tar'...{C_RESET}")
        import subprocess
        try:
            # Fallback to system command (works on modern Windows 10+ and Linux)
            subprocess.run(["tar", "-xf", filepath, "-C", target_dir], check=True)
            print(f"{C_GREEN}[✔] Extracted successfully using system 'tar' command!{C_RESET}")
            return True
        except Exception as se:
            print(f"{C_RED}[✘] Failed to extract using system 'tar' command: {se}{C_RESET}")
            print(f"{C_YELLOW}Please manually extract '{filepath}' into the '{target_dir}' directory.{C_RESET}")
            return False

def configure_system():
    config_file = 'config.json'
    default_config = {
        "repository_url_tc3": "http://localhost:7200/repositories/darpa-tc3",
        "repository_url_optc": "http://localhost:7200/repositories/darpa-optc-1day",
        "repository_url_nodlink": "http://localhost:7200/repositories/simulated-nodlink",
        "openai_api_key": "<API_KEY>",
        "nvidia_api_key": "<API_KEY>"
    }
    
    if os.path.exists(config_file):
        print(f"\n{C_GREEN}[✔] config.json already exists. Preserving configurations.{C_RESET}")
        return
        
    print(f"\n{C_CYAN}Configuring system settings (config.json)...{C_RESET}")
    
    openai_key = "<API_KEY>"
    nvidia_key = "<API_KEY>"
    
    # Prompt for API keys in interactive mode
    if '--non-interactive' not in sys.argv and '--auto' not in sys.argv:
        try:
            choice = input(f"Do you want to enter your NVIDIA / OpenAI API keys now? (y/N): ").strip().lower()
            if choice == 'y':
                nvidia_input = input("Enter your NVIDIA API Key (press Enter to skip): ").strip()
                if nvidia_input:
                    nvidia_key = nvidia_input
                openai_input = input("Enter your OpenAI API Key (press Enter to skip): ").strip()
                if openai_input:
                    openai_key = openai_input
        except (KeyboardInterrupt, EOFError):
            pass
            
    default_config["nvidia_api_key"] = nvidia_key
    default_config["openai_api_key"] = openai_key
    
    with open(config_file, 'w') as f:
        json.dump(default_config, f, indent=2)
    print(f"{C_GREEN}[✔] Created config.json successfully!{C_RESET}")

def main():
    print_banner()
    
    # Automatically download recommended files in non-interactive/auto mode
    is_auto = '--non-interactive' in sys.argv or '--auto' in sys.argv
    
    to_download = []
    
    if is_auto:
        print(f"{C_YELLOW}Running in automatic (non-interactive) mode.{C_RESET}")
        print(f"Downloading recommended files: dataset and graphdb_repos...\n")
        to_download = ['1', '2']
    else:
        print(f"{C_BOLD}Select the files you want to download and extract:{C_RESET}")
        for k, v in ZENODO_FILES.items():
            print(f"  {C_CYAN}[{k}]{C_RESET} {v['name']} - {v['desc']}")
        print(f"  {C_CYAN}[4]{C_RESET} All of the above")
        print(f"  {C_CYAN}[5]{C_RESET} Recommended Only (dataset + preconfigured GraphDB repositories)")
        print(f"  {C_CYAN}[Q]{C_RESET} Quit\n")
        
        try:
            choice = input("Enter your choice (e.g. 1, 2 or 5): ").strip().lower()
            if choice == 'q':
                print(f"{C_YELLOW}Exiting setup.{C_RESET}")
                return
            elif choice == '4':
                to_download = ['1', '2', '3']
            elif choice == '5' or choice == '':
                to_download = ['1', '2']
            elif choice in ['1', '2', '3']:
                to_download = [choice]
            else:
                print(f"{C_RED}Invalid choice. Exiting.{C_RESET}")
                return
        except (KeyboardInterrupt, EOFError):
            print(f"\n{C_YELLOW}Cancelled by user.{C_RESET}")
            return
            
    # Download and extract the chosen files
    for key in to_download:
        info = ZENODO_FILES[key]
        filepath = info['name']
        
        # Download
        if not os.path.exists(filepath):
            success = download_file(info['url'], filepath)
            if not success:
                continue
        else:
            print(f"\n{C_GREEN}[✔] Archive '{filepath}' already exists. Skipping download.{C_RESET}")
            
        # Extract
        extract_file(filepath, info['target_dir'])
        
        # Post-extraction cleaning of the archive to save space (optional, let's ask or keep to be safe)
        if is_auto:
            try:
                os.remove(filepath)
                print(f"{C_YELLOW}Cleaned up archive '{filepath}' to save space.{C_RESET}")
            except Exception:
                pass
        else:
            try:
                clean = input(f"Do you want to delete the archive file '{filepath}' to save disk space? (Y/n): ").strip().lower()
                if clean != 'n':
                    os.remove(filepath)
                    print(f"{C_YELLOW}Deleted archive '{filepath}'.{C_RESET}")
            except (KeyboardInterrupt, EOFError):
                pass
                
    # Configure config.json
    configure_system()
    
    # Print next steps instructions
    print(f"\n{C_GREEN}========================================================================{C_RESET}")
    print(f"{C_BOLD}{C_GREEN}                           SETUP COMPLETE!{C_RESET}")
    print(f"{C_GREEN}========================================================================{C_RESET}")
    print(f"{C_CYAN}Next Steps:{C_RESET}")
    print(f" 1. Activate your Conda environment:")
    print(f"    {C_BOLD}conda activate env-ocrapt{C_RESET}")
    print(f" 2. Launch your GraphDB Workbench (http://localhost:7200/)")
    if '2' in to_download:
        print(f" 3. Quick GraphDB Setup:")
        print(f"    - Copy/Extract the 'repositories' directory from the extracted 'GraphDB_repositories/repositories'")
        print(f"      and overwrite the repositories directory in your local GraphDB data folder.")
        print(f"      (Usually: {C_BOLD}%USERPROFILE%/.graphdb/data/{C_RESET} or similar)")
    print(f" 4. Run the OCR-APT detection pipeline:")
    print(f"    {C_BOLD}cd bash_src{C_RESET}")
    print(f"    {C_BOLD}bash ocrapt-detection.sh{C_RESET}")
    print(f"========================================================================\n")

if __name__ == '__main__':
    main()
