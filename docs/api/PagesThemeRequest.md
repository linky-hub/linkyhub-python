# PagesThemeRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**theme** | [**PagesThemeRequestTheme**](PagesThemeRequestTheme.md) |  | 
**draft** | **bool** | Write the theme into the page’s draft instead of the live page; see drafts.publish. | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request import PagesThemeRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequest from a JSON string
pages_theme_request_instance = PagesThemeRequest.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequest.to_json())

# convert the object into a dict
pages_theme_request_dict = pages_theme_request_instance.to_dict()
# create an instance of PagesThemeRequest from a dict
pages_theme_request_from_dict = PagesThemeRequest.from_dict(pages_theme_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


