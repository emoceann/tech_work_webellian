class NotFoundError(Exception):
    def __init__(self, resource: str, resource_id: object) -> None:
        super().__init__(f"{resource} with id '{resource_id}' not found")
        self.resource = resource
        self.resource_id = resource_id


class ConflictError(Exception):
    def __init__(self, message: str) -> None:
        super().__init__(message)
