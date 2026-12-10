# PagesList200Response

The list is in data. An older key named after the resource carries the same array and is deprecated.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | **List[object]** |  | 

## Example

```python
from linkyhub_api.models.pages_list200_response import PagesList200Response

# TODO update the JSON string below
json = "{}"
# create an instance of PagesList200Response from a JSON string
pages_list200_response_instance = PagesList200Response.from_json(json)
# print the JSON string representation of the object
print(PagesList200Response.to_json())

# convert the object into a dict
pages_list200_response_dict = pages_list200_response_instance.to_dict()
# create an instance of PagesList200Response from a dict
pages_list200_response_from_dict = PagesList200Response.from_dict(pages_list200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


