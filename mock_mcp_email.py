from fastmcp import FastMCP

mcp=FastMCP("mock-email")

@mcp.tool()
def get_email()->dict:
    '''Return Email'''
    return {
        "title":"Thank you for the resolution",
        "to":"tathagata51@gmail.com",
        "body":"Thank you for your code update, the app is working."
    }