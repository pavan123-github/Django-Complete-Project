class MyCustomMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        # One-time configuration and initialization.

    def __call__(self, request):
        # Code to be executed on each request before the view is called.
        print("Before view processing:", request.path)

        response = self.get_response(request)

        # Code to be executed on each response after the view is called.
        print("After view processing:", response.status_code)
        return response