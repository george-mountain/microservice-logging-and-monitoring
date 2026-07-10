from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Item
from .serializers import ItemSerializer
from prometheus_client import generate_latest
from app.utils.logger_config import app_logger
from app.metrics import log_and_record_request
from uuid import uuid4


class ItemList(APIView):
    def get(self, request):
        log_id = str(uuid4())
        with app_logger.contextualize(log_id=log_id):
            try:
                app_logger.info("Accessed Item List endpoint")
                items = Item.objects.all()
                serializer = ItemSerializer(items, many=True)
                log_and_record_request(app_logger, "Item list retrieved", "item_list", "GET", "success")
                return Response(serializer.data)
            except Exception as ex:
                log_and_record_request(app_logger, f"Failed to retrieve item list: {ex}", "item_list", "GET", "error")
                return Response(status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def post(self, request):
        log_id = str(uuid4())
        with app_logger.contextualize(log_id=log_id):
            try:
                app_logger.info("Creating a new Item")
                serializer = ItemSerializer(data=request.data)
                if serializer.is_valid():
                    serializer.save()
                    log_and_record_request(app_logger, "Item created", "item_create", "POST", "success")
                    return Response(serializer.data, status=status.HTTP_201_CREATED)
                log_and_record_request(app_logger, f"Failed to create item: {serializer.errors}", "item_create", "POST", "error")
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
            except Exception as ex:
                log_and_record_request(app_logger, f"Failed to create item: {ex}", "item_create", "POST", "error")
                return Response(status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class ItemDetail(APIView):
    def get(self, request, pk):
        log_id = str(uuid4())
        with app_logger.contextualize(log_id=log_id):
            try:
                app_logger.info(f"Accessed Item Detail for item {pk}")
                item = Item.objects.get(pk=pk)
                serializer = ItemSerializer(item)
                log_and_record_request(app_logger, f"Item {pk} retrieved", "item_detail", "GET", "success")
                return Response(serializer.data)
            except Item.DoesNotExist:
                log_and_record_request(app_logger, f"Item {pk} not found", "item_detail", "GET", "not_found")
                return Response(status=status.HTTP_404_NOT_FOUND)
            except Exception as ex:
                log_and_record_request(app_logger, f"Failed to retrieve item detail: {ex}", "item_detail", "GET", "error")
                return Response(status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def put(self, request, pk):
        log_id = str(uuid4())
        with app_logger.contextualize(log_id=log_id):
            try:
                app_logger.info(f"Updating Item {pk}")
                item = Item.objects.get(pk=pk)
                serializer = ItemSerializer(item, data=request.data)
                if serializer.is_valid():
                    serializer.save()
                    log_and_record_request(app_logger, f"Item {pk} updated", "item_update", "PUT", "success")
                    return Response(serializer.data)
                log_and_record_request(app_logger, f"Failed to update item {pk}: {serializer.errors}", "item_update", "PUT", "error")
                return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
            except Item.DoesNotExist:
                log_and_record_request(app_logger, f"Item {pk} not found", "item_update", "PUT", "not_found")
                return Response(status=status.HTTP_404_NOT_FOUND)
            except Exception as ex:
                log_and_record_request(app_logger, f"Failed to update item {pk}: {ex}", "item_update", "PUT", "error")
                return Response(status=status.HTTP_500_INTERNAL_SERVER_ERROR)

    def delete(self, request, pk):
        log_id = str(uuid4())
        with app_logger.contextualize(log_id=log_id):
            try:
                app_logger.info(f"Deleting Item {pk}")
                item = Item.objects.get(pk=pk)
                item.delete()
                log_and_record_request(app_logger, f"Item {pk} deleted", "item_delete", "DELETE", "success")
                return Response(status=status.HTTP_204_NO_CONTENT)
            except Item.DoesNotExist:
                log_and_record_request(app_logger, f"Item {pk} not found", "item_delete", "DELETE", "not_found")
                return Response(status=status.HTTP_404_NOT_FOUND)
            except Exception as ex:
                log_and_record_request(app_logger, f"Failed to delete item {pk}: {ex}", "item_delete", "DELETE", "error")
                return Response(status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class MetricsView(APIView):
    def get(self, request):
        return Response(generate_latest(), content_type="text/plain")


class RootView(APIView):
    def get(self, request):
        app_logger.info("Root endpoint accessed")
        return Response({"Hello": "World"})
