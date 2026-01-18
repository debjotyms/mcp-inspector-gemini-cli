from fastmcp import FastMCP
import httpx
import dns.resolver

# Initialize the server
mcp = FastMCP("inspector-tool")

@mcp.tool()
async def check_website_headers(url: str) -> str:
    """
    Fetches the HTTP headers of a website to check for server type, caching, or security headers.
    Args:
        url: The full URL to check (e.g., https://google.com)
    """
    try:
        async with httpx.AsyncClient() as client:
            response = await client.head(url, follow_redirects=True)
            
        # Format headers nicely for the LLM
        headers_text = "\n".join([f"{k}: {v}" for k, v in response.headers.items()])
        return f"Status: {response.status_code}\n\nHeaders:\n{headers_text}"
    except Exception as e:
        return f"Error fetching headers: {str(e)}"

@mcp.tool()
def lookup_dns(domain: str, record_type: str = "A") -> str:
    """
    Performs a DNS lookup for a domain.
    Args:
        domain: The domain name (e.g., google.com)
        record_type: The DNS record type (A, AAAA, MX, TXT, NS)
    """
    try:
        answers = dns.resolver.resolve(domain, record_type)
        results = [r.to_text() for r in answers]
        return f"DNS {record_type} records for {domain}:\n" + "\n".join(results)
    except Exception as e:
        return f"DNS Lookup failed: {str(e)}"

if __name__ == "__main__":
    mcp.run(transport="sse")