# PagesUpdateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**seo_title** | **str** |  | [optional] 
**seo_description** | **str** |  | [optional] 
**og_image_url** | **str** | Share image (og:image), 1200×630 works best; upload with POST /media. null uses the generated card. | [optional] 
**custom_css** | **str** |  | [optional] 
**hide_branding** | **bool** |  | [optional] 
**link_settings** | [**PagesUpdateRequestLinkSettings**](PagesUpdateRequestLinkSettings.md) |  | [optional] 

## Example

```python
from linkyhub_api.models.pages_update_request import PagesUpdateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PagesUpdateRequest from a JSON string
pages_update_request_instance = PagesUpdateRequest.from_json(json)
# print the JSON string representation of the object
print(PagesUpdateRequest.to_json())

# convert the object into a dict
pages_update_request_dict = pages_update_request_instance.to_dict()
# create an instance of PagesUpdateRequest from a dict
pages_update_request_from_dict = PagesUpdateRequest.from_dict(pages_update_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


