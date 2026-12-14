# Health200Response


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**status** | **str** |  | 
**api_version** | **str** |  | [optional] 
**uptime_seconds** | **float** |  | [optional] 
**checks** | **object** |  | [optional] 

## Example

```python
from linkyhub_api.models.health200_response import Health200Response

# TODO update the JSON string below
json = "{}"
# create an instance of Health200Response from a JSON string
health200_response_instance = Health200Response.from_json(json)
# print the JSON string representation of the object
print(Health200Response.to_json())

# convert the object into a dict
health200_response_dict = health200_response_instance.to_dict()
# create an instance of Health200Response from a dict
health200_response_from_dict = Health200Response.from_dict(health200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


