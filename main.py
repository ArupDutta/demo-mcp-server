from fastmcp import FastMCP


app = FastMCP("demo mcp server")


@app.tool
def add_number(a: int, b: int) -> int:
    """ Given two integer number, the function returns their sum.
    """
    result = a+b

    return(result)


if __name__ == "__main__":
    app.run(transport="http", host="0.0.0.0", port=8000)