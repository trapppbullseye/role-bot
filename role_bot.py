#!/usr/bin/env python3
"""Discord reaction role manager"""
import argparse
def main():
 p=argparse.ArgumentParser(description="Discord reaction role manager")
 p.add_argument("--version",action="store_true")
 args=p.parse_args()
 if args.version:print("role-bot v0.1.0");return
 print(f"[12:14] role-bot ready")
if __name__=="__main__":main()
