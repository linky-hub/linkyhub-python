# PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAnalytics

The analytics dashboard and summary email.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**link_detail_range** | **str** | Range a link’s detail opens on. Default 30d. | [optional] 
**campaigns** | **bool** | Show a Campaigns table (utm_source / medium / campaign on visits). Default false. | [optional] 
**geo** | **str** | Places below country level. Default country (no extra table). | [optional] 
**funnel** | **bool** | Show the view → product click → checkout → paid funnel and revenue by source. Default false. | [optional] 
**digest** | **str** | The email summary: weekly (Mondays, last 7 days) or monthly (first Monday, last 28 days). Default weekly. | [optional] 
**digest_recipients** | **str** | Extra addresses for the summary, comma-separated. The account email always gets it. | [optional] 
**digest_top_links** | **bool** | Summary: list the top links. Default false. | [optional] 
**digest_countries** | **bool** | Summary: list the top countries. Default false. | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_page_settings_analytics import PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAnalytics

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAnalytics from a JSON string
pages_theme_request_theme_responsive_mobile_components_page_settings_analytics_instance = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAnalytics.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAnalytics.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_analytics_dict = pages_theme_request_theme_responsive_mobile_components_page_settings_analytics_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAnalytics from a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_analytics_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsAnalytics.from_dict(pages_theme_request_theme_responsive_mobile_components_page_settings_analytics_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


