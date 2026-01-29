#!/usr/bin/env python3
import argparse
import json
from parser.resume_parser import ResumeParser

def main():
    parser = argparse.ArgumentParser(description="Resume Parser - Extract info from PDF/DOCX")
    parser.add_argument("file", help="Path to PDF or Word file")
    parser.add_argument("--output", "-o", help="Save results to JSON file")
    args = parser.parse_args()

    print(f"Parsing {args.file}...")
    
    try:
        rp = ResumeParser()
        result = rp.parse(args.file)
        
        print("\n" + "="*50)
        print("EXTRACTED INFORMATION")
        print("="*50)
        print(f"Name: {result.get('name', 'Not found')}")
        print(f"Email: {result.get('email', 'Not found')}")
        print(f"Phone: {result.get('phone', 'Not found')}")
        print(f"Skills ({len(result.get('skills', []))}): {', '.join(result.get('skills', []))}")
        print("="*50)
        
        if args.output:
            with open(args.output, 'w', encoding='utf-8') as f:
                json.dump(result, f, indent=2, ensure_ascii=False)
            print(f"\nSaved to: {args.output}")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()