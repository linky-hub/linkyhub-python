# ProductsCreateRequestImagesInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**url** | **str** |  | 
**alt** | **str** | What the image shows, for screen readers. | [optional] 

## Example

```python
from linkyhub_api.models.products_create_request_images_inner import ProductsCreateRequestImagesInner

# TODO update the JSON string below
json = "{}"
# create an instance of ProductsCreateRequestImagesInner from a JSON string
products_create_request_images_inner_instance = ProductsCreateRequestImagesInner.from_json(json)
# print the JSON string representation of the object
print(ProductsCreateRequestImagesInner.to_json())

# convert the object into a dict
products_create_request_images_inner_dict = products_create_request_images_inner_instance.to_dict()
# create an instance of ProductsCreateRequestImagesInner from a dict
products_create_request_images_inner_from_dict = ProductsCreateRequestImagesInner.from_dict(products_create_request_images_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


