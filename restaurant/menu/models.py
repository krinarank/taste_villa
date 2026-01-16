from django.db import models

# Food Item Category
class FoodItemCategory(models.Model):
    food_item_cat_id = models.AutoField(primary_key=True)
    category_name = models.CharField(max_length=255)

    def __str__(self):
        return self.category_name


# Food Item Sub Category
class FoodItemSubCategory(models.Model):
    sub_cat_id = models.AutoField(primary_key=True)
    subcategory_name = models.CharField(max_length=255)
    food_item_cat = models.ForeignKey(FoodItemCategory, on_delete=models.CASCADE, related_name="subcategories")

    def __str__(self):
        return f"{self.subcategory_name} ({self.food_item_cat.category_name})"


# Food Item
class FoodItem(models.Model):
    food_item_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    is_available = models.BooleanField(default=True)
    calories = models.PositiveIntegerField()
    sub_category = models.ForeignKey(FoodItemSubCategory, on_delete=models.CASCADE, related_name="food_items")

    def __str__(self):
        return self.name


# Food Item Image
class FoodItemImage(models.Model):
    img_id = models.AutoField(primary_key=True)
    img_url = models.ImageField(upload_to='food_images/')
    uploaded_date = models.DateTimeField(auto_now_add=True)
    food_item = models.ForeignKey(FoodItem, on_delete=models.CASCADE, related_name="images")

    def __str__(self):
        return f"Image for {self.food_item.name}"
