# ProfileGet200ResponseData


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**id** | **str** | The creator’s id: the same as the access token’s sub. | 
**username** | **str** |  | 
**display_name** | **str** |  | 
**avatar_url** | **str** |  | 
**url** | **str** | Their public page. | 

## Example

```python
from linkyhub_api.models.profile_get200_response_data import ProfileGet200ResponseData

# TODO update the JSON string below
json = "{}"
# create an instance of ProfileGet200ResponseData from a JSON string
profile_get200_response_data_instance = ProfileGet200ResponseData.from_json(json)
# print the JSON string representation of the object
print(ProfileGet200ResponseData.to_json())

# convert the object into a dict
profile_get200_response_data_dict = profile_get200_response_data_instance.to_dict()
# create an instance of ProfileGet200ResponseData from a dict
profile_get200_response_data_from_dict = ProfileGet200ResponseData.from_dict(profile_get200_response_data_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


