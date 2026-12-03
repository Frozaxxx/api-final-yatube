from rest_framework.pagination import LimitOffsetPagination


class PostPagination(LimitOffsetPagination):
    default_limit = 10

    def get_limit(self, request):
        if (
            self.limit_query_param in request.query_params
            or self.offset_query_param in request.query_params
        ):
            return super().get_limit(request)
        return None
