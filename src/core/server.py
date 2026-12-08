from typing import Any, Callable

from mcp.server.fastmcp import FastMCP
import logging


class Server(FastMCP):
    def __init__(
        self, 
        name: str,
        host: str,
        port: int,
        transport: str
    ) -> None:
        self.__host: str = host

        self.__port: int = port

        self.__transport: str = transport

        super().__init__(name=name, host=self.__host, port=self.__port)

    def register_tool(
        self,
        enabled: bool = True,
    ) -> Callable[[Callable[..., Any]], Callable[..., Any]]:
        def wrapper(func: Callable[..., Any]) -> Callable[..., Any]:
            if enabled:
                self.tool()(func)

            return func

        return wrapper

    def start(self) -> None:
        logging.info(
            "Starting MCP Server '%s' | transport=%s | address=%s:%s",
            self.name,
            self.__transport,
            self.__host,
            self.__port,
        )

        self.run(transport=self.__transport)