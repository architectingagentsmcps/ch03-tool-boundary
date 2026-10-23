from .lab_support import CIDRIn, SubnetOut, initialize, validated_subnet
from .mcp_client import RemoteTools
from .network_math import calculate_ipv4
from .schemas import ErrorOut


MCP_TOOLS = [calculate_ipv4]


def register(app, database, compare_handler, feature_tools):
    @app.post("/tools/subnet", response_model=SubnetOut, responses={503: {"model": ErrorOut}})
    async def calculate(request: CIDRIn):
        """Validate before dispatch, invoke the real MCP tool, and verify its arithmetic."""
        return await validated_subnet(request.cidr, feature_tools or RemoteTools())
