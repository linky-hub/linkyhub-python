# PagesResponsiveRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**responsive** | [**PagesThemeRequestThemeResponsive**](PagesThemeRequestThemeResponsive.md) |  | 

## Example

```python
from linkyhub_api.models.pages_responsive_request import PagesResponsiveRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PagesResponsiveRequest from a JSON string
pages_responsive_request_instance = PagesResponsiveRequest.from_json(json)
# print the JSON string representation of the object
print(PagesResponsiveRequest.to_json())

# convert the object into a dict
pages_responsive_request_dict = pages_responsive_request_instance.to_dict()
# create an instance of PagesResponsiveRequest from a dict
pages_responsive_request_from_dict = PagesResponsiveRequest.from_dict(pages_responsive_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


