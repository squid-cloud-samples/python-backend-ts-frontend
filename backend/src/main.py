"""
Here you can define different backend functions that:
1 - Can be called from the frontend
2 - Can secure data access
3 - Can be called as a trigger
4 - Can define a webhook
5 - Can be called as a scheduler
6 - And much more

Note: This code will be executed in a secure environment and can perform any operation including
database access, API calls, etc.

For more information and examples see: https://docs.getsquid.ai/docs/sdk/backend-sdk/
"""

from datetime import datetime

from squidcloud_backend import SquidProject, SquidService, secure_database, webhook
from squidcloud_backend.types import WebhookRequest


class ExampleService(SquidService):
    # TODO: !!!IMPORTANT!!! - Replace this function with your own granular security rules
    @secure_database("all", "built_in_db")
    def allow_all_access_to_built_in_db(self) -> bool:
        return True

    @webhook("example-service-webhook")
    async def handle_example_service_webhook(
        self, request: WebhookRequest
    ) -> dict:
        response = {
            "message": "Pythonic hello from 'example-service-webhook'!",
            "date": datetime.now().isoformat(),
            "app_id": self.context.get("appId"),
        }

        print(response)  # This message will appear in the "Logs" tab of the Squid Console.
        return self.create_webhook_response(body=response, status_code=200)


project = SquidProject()
