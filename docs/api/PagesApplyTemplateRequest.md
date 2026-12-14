# PagesApplyTemplateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**template_id** | **str** | The template id. | 
**mode** | **str** |  | [optional] 

## Example

```python
from linkyhub_api.models.pages_apply_template_request import PagesApplyTemplateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PagesApplyTemplateRequest from a JSON string
pages_apply_template_request_instance = PagesApplyTemplateRequest.from_json(json)
# print the JSON string representation of the object
print(PagesApplyTemplateRequest.to_json())

# convert the object into a dict
pages_apply_template_request_dict = pages_apply_template_request_instance.to_dict()
# create an instance of PagesApplyTemplateRequest from a dict
pages_apply_template_request_from_dict = PagesApplyTemplateRequest.from_dict(pages_apply_template_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


