# PagesUpdateRequestLinkSettings

Page link defaults. Per-link settings win. null resets to defaults (direct routing, nofollow).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**link_routing** | **str** |  | [optional] 
**utm_source** | **str** |  | [optional] 
**utm_medium** | **str** |  | [optional] 
**utm_campaign** | **str** |  | [optional] 
**utm_content** | **str** |  | [optional] 
**default_follow** | **str** |  | [optional] 
**auto_sponsored** | **bool** |  | [optional] 
**sponsored_domains** | **List[str]** |  | [optional] 
**follow_domains** | **List[str]** |  | [optional] 
**nofollow_domains** | **List[str]** |  | [optional] 
**default_gate** | **str** | Mark every link on the page as sensitive or age-restricted (links can override). | [optional] 
**attribution_days** | **int** | Credit a sale to the last link clicked within this many days (0 &#x3D; off). | [optional] 

## Example

```python
from linkyhub_api.models.pages_update_request_link_settings import PagesUpdateRequestLinkSettings

# TODO update the JSON string below
json = "{}"
# create an instance of PagesUpdateRequestLinkSettings from a JSON string
pages_update_request_link_settings_instance = PagesUpdateRequestLinkSettings.from_json(json)
# print the JSON string representation of the object
print(PagesUpdateRequestLinkSettings.to_json())

# convert the object into a dict
pages_update_request_link_settings_dict = pages_update_request_link_settings_instance.to_dict()
# create an instance of PagesUpdateRequestLinkSettings from a dict
pages_update_request_link_settings_from_dict = PagesUpdateRequestLinkSettings.from_dict(pages_update_request_link_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


