# PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsDomain


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**redirect_platform_url** | **bool** | Send visitors of linkyhub.net/{username} to the creator’s own domain. Default false. | [optional] 
**www_preference** | **str** | Canonical form of the own domain. Default apex (as connected). | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_page_settings_domain import PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsDomain

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsDomain from a JSON string
pages_theme_request_theme_responsive_mobile_components_page_settings_domain_instance = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsDomain.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsDomain.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_domain_dict = pages_theme_request_theme_responsive_mobile_components_page_settings_domain_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsDomain from a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_domain_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsDomain.from_dict(pages_theme_request_theme_responsive_mobile_components_page_settings_domain_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


