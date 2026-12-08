from typing import Union
from mcp.server import MCPServer
import logging


class Server(MCPServer):
    def __init__(
        self, 
        name: str,
        host: str,
        port: Union[str, int], 
        transport: str
    ) -> None:
        self.__host: str = host

        self.__port: str = port

        self.__transport: str = transport

        super().__init__(name)

    def start(self) -> None:
        logging.info(
            "Starting MCP Server '%s' | transport=%s | address=%s:%s",
            self.name,
            self.__transport,
            self.__host,
            self.__port,
        )

        self.run(
            host=self.__host,
            port=self.__port,
            transport=self.__transport,
        )