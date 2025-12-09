from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    daily_calorie_target: Optional[int]=None
    protein_percent: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    daily_calorie_target: Optional[int]=None
    protein_percent: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class FoodItems(BaseModel):
    name: Optional[str]=None
    calories_per_100g: Optional[float]=None
    protein_g: Optional[float]=None
    carbs_g: Optional[float]=None
    fat_g: Optional[float]=None


class ReadFoodItems(BaseModel):
    name: Optional[str]=None
    calories_per_100g: Optional[float]=None
    protein_g: Optional[float]=None
    carbs_g: Optional[float]=None
    fat_g: Optional[float]=None
    class Config:
        from_attributes = True


class Recipes(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    prep_time_min: Optional[int]=None
    is_public: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadRecipes(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    prep_time_min: Optional[int]=None
    is_public: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class RecipeIngredients(BaseModel):
    recipe_id: int
    food_item_id: int
    quantity: Optional[float]=None
    unit: Optional[str]=None


class ReadRecipeIngredients(BaseModel):
    recipe_id: int
    food_item_id: int
    quantity: Optional[float]=None
    unit: Optional[str]=None
    class Config:
        from_attributes = True


class DailyLogs(BaseModel):
    user_id: Optional[int]=None
    log_time_dt: Optional[Any]=None
    recipe_id: Optional[int]=None
    food_item_id: Optional[int]=None
    serving_quantity: Optional[float]=None


class ReadDailyLogs(BaseModel):
    user_id: Optional[int]=None
    log_time_dt: Optional[Any]=None
    recipe_id: Optional[int]=None
    food_item_id: Optional[int]=None
    serving_quantity: Optional[float]=None
    class Config:
        from_attributes = True




class PostFoodItems(BaseModel):
    name: Optional[str]=None
    calories_per_100g: Optional[Any]=None
    protein_g: Optional[Any]=None
    carbs_g: Optional[Any]=None
    fat_g: Optional[Any]=None

    class Config:
        from_attributes = True



class PostRecipes(BaseModel):
    user_id: Optional[int]=None
    title: Optional[str]=None
    prep_time_min: Optional[int]=None
    is_public: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostRecipeIngredients(BaseModel):
    recipe_id: int = Field(...)
    food_item_id: int = Field(...)
    quantity: Optional[Any]=None
    unit: Optional[str]=None

    class Config:
        from_attributes = True



class PutRecipeIngredientsRecipeId(BaseModel):
    recipe_id: int = Field(...)
    food_item_id: int = Field(...)
    quantity: Optional[Any]=None
    unit: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    daily_calorie_target: Optional[int]=None
    protein_percent: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    daily_calorie_target: Optional[int]=None
    protein_percent: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutFoodItemsId(BaseModel):
    id: int = Field(...)
    name: Optional[str]=None
    calories_per_100g: Optional[Any]=None
    protein_g: Optional[Any]=None
    carbs_g: Optional[Any]=None
    fat_g: Optional[Any]=None

    class Config:
        from_attributes = True



class PostDailyLogs(BaseModel):
    user_id: Optional[int]=None
    log_time_dt: Optional[str]=None
    recipe_id: Optional[int]=None
    food_item_id: Optional[int]=None
    serving_quantity: Optional[Any]=None

    class Config:
        from_attributes = True



class PutDailyLogsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    log_time_dt: Optional[str]=None
    recipe_id: Optional[int]=None
    food_item_id: Optional[int]=None
    serving_quantity: Optional[Any]=None

    class Config:
        from_attributes = True



class PutRecipesId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    title: Optional[str]=None
    prep_time_min: Optional[int]=None
    is_public: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetDailyLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_daily_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipesIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteFoodItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_food_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteDailyLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_daily_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRecipeIngredientsRecipeIdQueryParams(BaseModel):
    """Query parameter validation for get_recipe_ingredients_recipe_id"""
    recipe_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True


class DeleteRecipeIngredientsRecipeIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipe_ingredients_recipe_id"""
    recipe_id: Optional[int] = Field(None)

    class Config:
        populate_by_name = True
