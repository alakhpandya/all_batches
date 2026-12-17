from mcp.server.fastmcp import FastMCP

mcp = FastMCP(name="Google MCP Server")

@mcp.tool()
def get_exchange_rate(base_currency: str, target_currency: str) -> str:
    """
    Fetches the currency exchange rate between two currencies. Available exchanges:
    USD -> INR
    INR -> USD
    USD -> EUR
    EUR -> USD
    """
    rates = {
        ("USD", "INR") : 90,
        ("INR", "USD") : 0.011,
        ("USD", "EUR") : 0.92,
        ("EUR", "USD") : 1.09
    }

    pair = (base_currency.upper(), target_currency.upper())
    # rate = rates[pair]
    rate = rates.get(pair, "Currency not found")

    return f"The exchange rate from {base_currency} to {target_currency} is {rate}"

@mcp.tool()
def time_zone_converter(source: str, destination: str) -> str:
    """
    Takes the names of time zones of two locations (eg. IST, EST) and returns a string that includes the adjustment needed. Available conversions:
    IST -> GMT
    GMT -> IST
    IST -> EST
    EST -> IST
    """
    time_adj = {
        ("IST", "GMT") : -5.5,
        ("GMT", "IST") : +5.5,
        ("IST", "EST") : -8.5,
        ("EST", "IST") : +8.5
    } 

    pair = (source.upper(), destination.upper())
    adjustment = time_adj.get(pair, "Time zone not found")

    return f"To convert from {source} time to {destination} time you need to add {adjustment} hours in {source} time."


if __name__ == "__main__":
    mcp.run()