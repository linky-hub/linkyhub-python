# PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsFooter


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**align** | **str** | Default start. | [optional] 
**spacing** | **int** | Space above the footer in px. Default 56. | [optional] 
**opacity** | **float** | Footer opacity at full dimming, 0–1. Default 0.5. | [optional] 
**links** | [**List[PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsFooterLinksInner]**](PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsFooterLinksInner.md) | Extra links (imprint, privacy). The Report link always stays. Extra line of text: the footerText label. | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_page_settings_footer import PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsFooter

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsFooter from a JSON string
pages_theme_request_theme_responsive_mobile_components_page_settings_footer_instance = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsFooter.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsFooter.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_footer_dict = pages_theme_request_theme_responsive_mobile_components_page_settings_footer_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsFooter from a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_footer_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsFooter.from_dict(pages_theme_request_theme_responsive_mobile_components_page_settings_footer_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


