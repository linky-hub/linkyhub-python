# PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsRedirects

Creator-defined path redirects (301/302/308).

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**rules** | [**List[PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsRedirectsRulesInner]**](PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsRedirectsRulesInner.md) | Path redirects under the page (/{username}/from, or /from on a custom domain). Default none. | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_page_settings_redirects import PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsRedirects

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsRedirects from a JSON string
pages_theme_request_theme_responsive_mobile_components_page_settings_redirects_instance = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsRedirects.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsRedirects.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_redirects_dict = pages_theme_request_theme_responsive_mobile_components_page_settings_redirects_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsRedirects from a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_redirects_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsRedirects.from_dict(pages_theme_request_theme_responsive_mobile_components_page_settings_redirects_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


