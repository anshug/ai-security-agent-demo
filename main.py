import ipaddress
import sys

def main():
    if len(sys.argv) != 2:
        print("Usage: python main.py <ip>")
        sys.exit(1)

    # Validate before anything reaches the agent prompts.
    try:
        ip = str(ipaddress.ip_address(sys.argv[1].strip()))
    except ValueError:
        print("Error: please provide a valid IPv4 or IPv6 address.")
        sys.exit(1)

    from crew import build_crew  # imported here so invalid input exits first

    crew = build_crew(ip)
    result = crew.kickoff()
    print("\n=== RESULT ===\n")
    print(result)

if __name__ == "__main__":
    main()
