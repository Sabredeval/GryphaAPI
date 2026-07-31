from rest_framework import generics, serializers
from rest_framework.response import Response


class HealthSerializer(serializers.Serializer):
    status = serializers.CharField()


class HealthView(generics.GenericAPIView):
    authentication_classes = ()
    permission_classes = ()
    serializer_class = HealthSerializer

    def get(self, request):
        serializer = self.get_serializer({"status": "ok"})
        return Response(serializer.data)
