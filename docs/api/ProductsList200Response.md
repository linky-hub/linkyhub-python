# ProductsList200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**List[ProductsList200ResponseDataInner]**](ProductsList200ResponseDataInner.md) |  | 
**products** | [**List[ProductsList200ResponseDataInner]**](ProductsList200ResponseDataInner.md) | Deprecated: the same array as data. | [optional] 
**next_cursor** | **str** | Pass as ?cursor&#x3D; for the next page; null on the last. | 

## Example

```python
from linkyhub_api.models.products_list200_response import ProductsList200Response

# TODO update the JSON string below
json = "{}"
# create an instance of ProductsList200Response from a JSON string
products_list200_response_instance = ProductsList200Response.from_json(json)
# print the JSON string representation of the object
print(ProductsList200Response.to_json())

# convert the object into a dict
products_list200_response_dict = products_list200_response_instance.to_dict()
# create an instance of ProductsList200Response from a dict
products_list200_response_from_dict = ProductsList200Response.from_dict(products_list200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


