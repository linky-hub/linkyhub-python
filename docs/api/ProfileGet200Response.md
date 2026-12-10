# ProfileGet200Response

The top-level fields repeat data and are deprecated.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**data** | [**ProfileGet200ResponseData**](ProfileGet200ResponseData.md) |  | 
**id** | **str** | The creator’s id: the same as the access token’s sub. | 
**username** | **str** |  | 
**display_name** | **str** |  | 
**avatar_url** | **str** |  | 
**url** | **str** | Their public page. | 
**bio** | **str** |  | 
**public_url** | **str** | Deprecated: use data.url. | 

## Example

```python
from linkyhub_api.models.profile_get200_response import ProfileGet200Response

# TODO update the JSON string below
json = "{}"
# create an instance of ProfileGet200Response from a JSON string
profile_get200_response_instance = ProfileGet200Response.from_json(json)
# print the JSON string representation of the object
print(ProfileGet200Response.to_json())

# convert the object into a dict
profile_get200_response_dict = profile_get200_response_instance.to_dict()
# create an instance of ProfileGet200Response from a dict
profile_get200_response_from_dict = ProfileGet200Response.from_dict(profile_get200_response_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


