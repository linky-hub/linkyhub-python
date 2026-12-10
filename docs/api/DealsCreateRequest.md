# DealsCreateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**brand_name** | **str** |  | 
**contact_email** | **str** |  | [optional] 
**value_cents** | **int** |  | [optional] 
**currency** | **str** |  | [optional] 

## Example

```python
from linkyhub_api.models.deals_create_request import DealsCreateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of DealsCreateRequest from a JSON string
deals_create_request_instance = DealsCreateRequest.from_json(json)
# print the JSON string representation of the object
print(DealsCreateRequest.to_json())

# convert the object into a dict
deals_create_request_dict = deals_create_request_instance.to_dict()
# create an instance of DealsCreateRequest from a dict
deals_create_request_from_dict = DealsCreateRequest.from_dict(deals_create_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


