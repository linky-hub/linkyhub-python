# PagesApplyRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**spec** | [**PagesApplyRequestSpec**](PagesApplyRequestSpec.md) |  | 
**prune** | **bool** | Remove blocks that have no key. Default false: they are left alone and listed as unmanaged. | [optional] 
**prune_fields** | **bool** | Clear block settings the live block has but the spec leaves out (default false: omitted settings are kept). null on a setting always clears it. | [optional] 
**allow_empty** | **bool** | Allow new blocks whose required content is empty. | [optional] 
**draft** | **bool** | Compare with (plan) or write to (apply) the page’s draft instead of the live page. | [optional] 
**publish** | **bool** | Default true: publish the page if it is not live yet. Ignored with draft. | [optional] 

## Example

```python
from linkyhub_api.models.pages_apply_request import PagesApplyRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PagesApplyRequest from a JSON string
pages_apply_request_instance = PagesApplyRequest.from_json(json)
# print the JSON string representation of the object
print(PagesApplyRequest.to_json())

# convert the object into a dict
pages_apply_request_dict = pages_apply_request_instance.to_dict()
# create an instance of PagesApplyRequest from a dict
pages_apply_request_from_dict = PagesApplyRequest.from_dict(pages_apply_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


