# MediaKitUpdateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**headline** | **str** |  | [optional] 
**bio** | **str** |  | [optional] 
**audience_note** | **str** |  | [optional] 
**rate_card** | **str** |  | [optional] 
**contact_email** | **str** | An email, or empty. | [optional] 
**show_views** | **bool** |  | 
**show_clicks** | **bool** |  | 
**show_countries** | **bool** |  | 
**show_devices** | **bool** |  | 
**show_top_links** | **bool** |  | 
**show_subscriber_count** | **bool** |  | 
**is_published** | **bool** |  | 

## Example

```python
from linkyhub_api.models.media_kit_update_request import MediaKitUpdateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of MediaKitUpdateRequest from a JSON string
media_kit_update_request_instance = MediaKitUpdateRequest.from_json(json)
# print the JSON string representation of the object
print(MediaKitUpdateRequest.to_json())

# convert the object into a dict
media_kit_update_request_dict = media_kit_update_request_instance.to_dict()
# create an instance of MediaKitUpdateRequest from a dict
media_kit_update_request_from_dict = MediaKitUpdateRequest.from_dict(media_kit_update_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


