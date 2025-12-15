from .models import *
from rest_framework import serializers

class UserProfileListSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'first_name']

class UserProfileDetailSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'


class UserProfileNameSerializers(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name']



class CategoryNameSerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['category_name',]

class CategoryListSerializers(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'category_name']

class StoreListSerializers(serializers.ModelSerializer):
    create_date = serializers.DateField(format='%d-%m-%Y')
    get_avg_rating = serializers.SerializerMethodField()
    get_avg_procent = serializers.SerializerMethodField()
    get_count_people = serializers.SerializerMethodField()

    class Meta:
        model = Store
        fields = ['id', 'store_name', 'store_image', 'create_date', 'get_avg_rating', 'get_avg_procent', 'get_count_people']

    def get_avg_rating(self, obj):
        return obj.get_avg_rating

    def get_avg_procent(selfs, obj):
        return obj.get_avg_procent

    def get_count_people(selfs, obj):
        return obj.get_count_people


class CategoryDetailSerializers(serializers.ModelSerializer):
    category_stores = StoreListSerializers(many=True, read_only=True)

    class Meta:
        model = Category
        fields = ['category_name', 'category_stores']


class ContactSerializers(serializers.ModelSerializer):
    class Meta:
        model =  Contact
        fields = ['contact_name', 'contact_number']

class AddressSerializers(serializers.ModelSerializer):
    class Meta:
        model =  Address
        fields = ['address_name']


class StoreMenuListSerializers(serializers.ModelSerializer):
    class Meta:
        model =  StoreMenu
        fields = ['id', 'menu_name']


class ProductSerializers(serializers.ModelSerializer):
    class Meta:
        model =  Product
        fields = ['id', 'product_name', 'product_image', 'description', 'price']


class StoreMenuDetailSerializers(serializers.ModelSerializer):
    menu_products = ProductSerializers(many=True, read_only=True)

    class Meta:
        model =  StoreMenu
        fields = ['menu_name', 'menu_products']


class OrderSerializers(serializers.ModelSerializer):
    class Meta:
        model =  Order
        fields = '__all__'


class OrderStatusSerializers(serializers.ModelSerializer):
    products = ProductSerializers()
    client = UserProfileNameSerializers()

    class Meta:
        model =  Order
        fields = ['id', 'products', 'client', 'status']


class CourierProductSerializers(serializers.ModelSerializer):
    class Meta:
        model =  CourierProduct
        fields = '__all__'


class ReviewCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'


class ReviewSerializers(serializers.ModelSerializer):
    client = UserProfileNameSerializers()
    created_date = serializers.DateField(format='%d-%m-%Y %H:%M')

    class Meta:
        model =  Review
        fields = ['client', 'text', 'courier', 'rating', 'created_date']


class StoreCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Store
        fields = '__all__'


class StoreDetailSerializers(serializers.ModelSerializer):
    create_date = serializers.DateField(format='%d-%m-%Y')
    category = CategoryNameSerializers()
    owner = UserProfileNameSerializers()
    store_contact = ContactSerializers(many=True, read_only=True)
    store_address = AddressSerializers(many=True, read_only=True)
    store_menus = StoreMenuDetailSerializers(many=True, read_only=True)
    store_reviews = ReviewSerializers(many=True, read_only=True)

    class Meta:
        model = Store
        fields = ['store_name', 'store_image', 'category', 'description',
                  'owner', 'create_date', 'store_contact', 'store_address',
                  'store_menus', 'store_reviews']