# PagesPlanRequestLinkSettings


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
from linkyhub_api.models.pages_plan_request_link_settings import PagesPlanRequestLinkSettings

# TODO update the JSON string below
json = "{}"
# create an instance of PagesPlanRequestLinkSettings from a JSON string
pages_plan_request_link_settings_instance = PagesPlanRequestLinkSettings.from_json(json)
# print the JSON string representation of the object
print(PagesPlanRequestLinkSettings.to_json())

# convert the object into a dict
pages_plan_request_link_settings_dict = pages_plan_request_link_settings_instance.to_dict()
# create an instance of PagesPlanRequestLinkSettings from a dict
pages_plan_request_link_settings_from_dict = PagesPlanRequestLinkSettings.from_dict(pages_plan_request_link_settings_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


