from rest_framework import generics, status
from rest_framework.filters import OrderingFilter

from django_filters.rest_framework import DjangoFilterBackend

from sales.models import Campaign, Enquiry, Lead, LeadFormField, LeadStage

from core.utils import api_response
from core.functions import paginate_instances

from api.sales.serializers import CampaignSerializer, EnquirySerializer, LeadSerializer, LeadFormFieldSerializer, LeadStageSerializer
from api.sales.filters import CampaignFilter, EnquiryFilter, LeadFilter, LeadFormFieldFilter, LeadStageFilter

# --------------------------------------------------
# CAMPAIGN LIST & CREATE VIEW
# --------------------------------------------------
class CampaignListView(generics.ListCreateAPIView):
    queryset = Campaign.active_objects.all()
    serializer_class = CampaignSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = CampaignFilter
    ordering_fields = ["date_added"]
    ordering = ["auto_id"]

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        paginated, pagination = paginate_instances(queryset, request)
        campaigns = self.get_serializer(paginated, many=True).data

        return api_response(
            message="Campaigns retrieved successfully",
            data={
                "campaigns": campaigns,
                "pagination": pagination
            },
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Campaign created successfully",
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return api_response(
            message="Campaign creation failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

# --------------------------------------------------
# CAMPAIGN RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
class CampaignDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Campaign.active_objects.all()
    serializer_class = CampaignSerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return api_response(
            message="Campaign retrieved successfully",
            data=serializer.data,
            status=status.HTTP_200_OK
        )

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop("partial", False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Campaign updated successfully",
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return api_response(
            message="Campaign update failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return api_response(
            message="Campaign deleted successfully",
            status=status.HTTP_200_OK
        )

# --------------------------------------------------
# ENQUIRY LIST & CREATE VIEW
# --------------------------------------------------
class EnquiryListView(generics.ListCreateAPIView):
    queryset = Enquiry.active_objects.all()
    serializer_class = EnquirySerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = EnquiryFilter
    ordering_fields = ["date_added"]
    ordering = ["auto_id"]

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        paginated, pagination = paginate_instances(queryset, request)
        enquiries = self.get_serializer(paginated, many=True).data

        return api_response(
            message="Enquiries retrieved successfully",
            data={
                "enquiries": enquiries,
                "pagination": pagination
            },
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Enquiry created successfully",
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return api_response(
            message="Enquiry creation failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

# --------------------------------------------------
# ENQUIRY RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
class EnquiryDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Enquiry.active_objects.all()
    serializer_class = EnquirySerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return api_response(
            message="Enquiry retrieved successfully",
            data=serializer.data,
            status=status.HTTP_200_OK
        )

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop("partial", False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Enquiry updated successfully",
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return api_response(
            message="Enquiry update failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return api_response(
            message="Enquiry deleted successfully",
            status=status.HTTP_200_OK
        )

# --------------------------------------------------
# LEAD LIST & CREATE VIEW
# --------------------------------------------------
class LeadListView(generics.ListCreateAPIView):
    queryset = Lead.active_objects.all()
    serializer_class = LeadSerializer
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_class = LeadFilter
    ordering_fields = ["date_added"]
    ordering = ["auto_id"]

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        paginated, pagination = paginate_instances(queryset, request)
        leads = self.get_serializer(paginated, many=True).data

        return api_response(
            message="Leads retrieved successfully",
            data={
                "leads": leads,
                "pagination": pagination
            },
            status=status.HTTP_200_OK
        )

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Lead created successfully",
                data=serializer.data,
                status=status.HTTP_201_CREATED
            )
        return api_response(
            message="Lead creation failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

# --------------------------------------------------
# LEAD RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
class LeadDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Lead.active_objects.all()
    serializer_class = LeadSerializer
    lookup_field = "slug"

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        serializer = self.get_serializer(instance)

        return api_response(
            message="Lead retrieved successfully",
            data=serializer.data,
            status=status.HTTP_200_OK
        )

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop("partial", False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        if serializer.is_valid():
            serializer.save()
            return api_response(
                message="Lead updated successfully",
                data=serializer.data,
                status=status.HTTP_200_OK
            )
        return api_response(
            message="Lead update failed",
            status=status.HTTP_400_BAD_REQUEST,
            serializer=serializer
        )

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.delete()
        return api_response(
            message="Lead deleted successfully",
            status=status.HTTP_200_OK
        )

# --------------------------------------------------
# LEAD FORM FIELD LIST & CREATE VIEW
# --------------------------------------------------
# class LeadFormFieldListView(generics.ListCreateAPIView):
#     queryset = LeadFormField.active_objects.all()
#     serializer_class = LeadFormFieldSerializer
#     filter_backends = [DjangoFilterBackend, OrderingFilter]
#     filterset_class = LeadFormFieldFilter
#     ordering_fields = ["date_added"]
#     ordering = ["auto_id"]

#     def list(self, request, *args, **kwargs):
#         queryset = self.filter_queryset(self.get_queryset())
#         paginated, pagination = paginate_instances(queryset, request)
#         lead_form_fields = self.get_serializer(paginated, many=True).data

#         return api_response(
#             message="Lead form field retrieved successfully",
#             data={
#                 "lead_form_fields": lead_form_fields,
#                 "pagination": pagination
#             },
#             status=status.HTTP_200_OK
#         )

#     def create(self, request, *args, **kwargs):
#         serializer = self.get_serializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return api_response(
#                 message="Lead form field created successfully",
#                 data=serializer.data,
#                 status=status.HTTP_201_CREATED
#             )
#         return api_response(
#             message="Failed to create lead form field",
#             status=status.HTTP_400_BAD_REQUEST,
#             serializer=serializer
#         )

# --------------------------------------------------
# LEAD FORM FIELD RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
# class LeadFormFieldDetailView(generics.RetrieveUpdateDestroyAPIView):
#     queryset = LeadFormField.active_objects.all()
#     serializer_class = LeadFormFieldSerializer
#     lookup_field = "slug"

#     def retrieve(self, request, *args, **kwargs):
#         instance = self.get_object()
#         serializer = self.get_serializer(instance)

#         return api_response(
#             message="Lead form field retrieved successfully",
#             data=serializer.data,
#             status=status.HTTP_200_OK
#         )

#     def update(self, request, *args, **kwargs):
#         partial = kwargs.pop("partial", False)
#         instance = self.get_object()
#         serializer = self.get_serializer(instance, data=request.data, partial=partial)
#         if serializer.is_valid():
#             serializer.save()
#             return api_response(
#                 message="Lead form field updated successfully",
#                 data=serializer.data,
#                 status=status.HTTP_200_OK
#             )
#         return api_response(
#             message="Failed to update lead form field",
#             status=status.HTTP_400_BAD_REQUEST,
#             serializer=serializer
#         )

#     def destroy(self, request, *args, **kwargs):
#         instance = self.get_object()
#         instance.delete()
#         return api_response(
#             message="Lead form field deleted successfully",
#             status=status.HTTP_200_OK
#         )

# --------------------------------------------------
# LEAD STAGE LIST & CREATE VIEW
# --------------------------------------------------
# class LeadStageListView(generics.ListCreateAPIView):
#     queryset = LeadStage.active_objects.all()
#     serializer_class = LeadStageSerializer
#     filter_backends = [DjangoFilterBackend, OrderingFilter]
#     filterset_class = LeadStageFilter
#     ordering_fields = ["date_added"]
#     ordering = ["auto_id"]

#     def list(self, request, *args, **kwargs):
#         queryset = self.filter_queryset(self.get_queryset())
#         paginated, pagination = paginate_instances(queryset, request)
#         lead_stage = self.get_serializer(paginated, many=True).data

#         return api_response(
#             message="Lead form field retrieved successfully",
#             data={
#                 "lead_stage": lead_stage,
#                 "pagination": pagination
#             },
#             status=status.HTTP_200_OK
#         )

#     def create(self, request, *args, **kwargs):
#         serializer = self.get_serializer(data=request.data)
#         if serializer.is_valid():
#             serializer.save()
#             return api_response(
#                 message="Lead stage created successfully",
#                 data=serializer.data,
#                 status=status.HTTP_201_CREATED
#             )
#         return api_response(
#             message="Failed to create lead stage",
#             status=status.HTTP_400_BAD_REQUEST,
#             serializer=serializer
#         )

# --------------------------------------------------
# LEAD STAGE RETRIVE UPDATE & DELETE VIEW
# --------------------------------------------------
# class LeadStageDetailView(generics.RetrieveUpdateDestroyAPIView):
#     queryset = LeadStage.active_objects.all()
#     serializer_class = LeadStageSerializer
#     lookup_field = "slug"

#     def retrieve(self, request, *args, **kwargs):
#         instance = self.get_object()
#         serializer = self.get_serializer(instance)

#         return api_response(
#             message="Lead stage retrieved successfully",
#             data=serializer.data,
#             status=status.HTTP_200_OK
#         )

#     def update(self, request, *args, **kwargs):
#         partial = kwargs.pop("partial", False)
#         instance = self.get_object()
#         serializer = self.get_serializer(instance, data=request.data, partial=partial)
#         if serializer.is_valid():
#             serializer.save()
#             return api_response(
#                 message="Lead stage updated successfully",
#                 data=serializer.data,
#                 status=status.HTTP_200_OK
#             )
#         return api_response(
#             message="Failed to update lead stage",
#             status=status.HTTP_400_BAD_REQUEST,
#             serializer=serializer
#         )

#     def destroy(self, request, *args, **kwargs):
#         instance = self.get_object()
#         instance.delete()
#         return api_response(
#             message="Lead stage deleted successfully",
#             status=status.HTTP_200_OK
#         )