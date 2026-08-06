import time
import logging
from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.types import ASGIApp

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

logger = logging.getLogger(__name__)


class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time = time.time()
        
        print(f"\n➡️  {request.method} {request.url.path}")
        print(f"   Client: {request.client.host if request.client else 'unknown'}")
        
        try:
            response = await call_next(request)
            process_time = time.time() - start_time
            
            status_emoji = "✅" if response.status_code < 400 else "❌"
            print(
                f"{status_emoji} {request.method} {request.url.path} - "
                f"Status: {response.status_code} - Time: {process_time:.3f}s\n"
            )
            
            return response
            
        except Exception as e:
            process_time = time.time() - start_time
            print(f"❌ ERROR in {request.method} {request.url.path}")
            print(f"   Exception: {type(e).__name__}: {str(e)}")
            print(f"   Time: {process_time:.3f}s\n")
            import traceback
            traceback.print_exc()
            raise
