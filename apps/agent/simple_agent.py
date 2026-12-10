from __future__ import annotations
 
import argparse
 
from rich import print_json
 
from apps.agent.context_client import answer_question
 
def main() -> None:
    parser = argparse.ArgumentParser(
        description="Simple governed agent stub that asks the Context API for tenant metadata."
    )
 
    parser.add_argument(
        "--question",
        default="What handbook context is available?",
        help="The user question the agent should answer.",
    )
 
    parser.add_argument(
        "--tenant-id",
        default="demo",
        help="Tenant ID used to query governed context metadata.",
    )
 
    parser.add_argument(
        "--api-url",
        default="http://localhost:8000",
        help="Base URL for the Context API.",
    )
 
    args = parser.parse_args()
 
    result = answer_question(
        question=args.question,
        tenant_id=args.tenant_id,
        api_url=args.api_url,
    )
 
    print_json(data=result)
 
if __name__ == "__main__":
    main()
