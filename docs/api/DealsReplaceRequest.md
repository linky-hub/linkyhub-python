# DealsReplaceRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**brand_name** | **str** |  | 
**contact_name** | **str** |  | [optional] 
**contact_email** | **str** |  | [optional] 
**brand_url** | **str** |  | [optional] 
**value_cents** | **int** |  | [optional] 
**currency** | **str** |  | [optional] 
**deliverables** | **List[str]** | One entry per deliverable. | [optional] 
**due_at** | **datetime** |  | [optional] 
**stage** | **str** |  | [optional] 

## Example

```python
from linkyhub_api.models.deals_replace_request import DealsReplaceRequest

# TODO update the JSON string below
json = "{}"
# create an instance of DealsReplaceRequest from a JSON string
deals_replace_request_instance = DealsReplaceRequest.from_json(json)
# print the JSON string representation of the object
print(DealsReplaceRequest.to_json())

# convert the object into a dict
deals_replace_request_dict = deals_replace_request_instance.to_dict()
# create an instance of DealsReplaceRequest from a dict
deals_replace_request_from_dict = DealsReplaceRequest.from_dict(deals_replace_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


