# PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPosts

Your own blog: article pages, an index, an RSS feed and sitemap entries.

## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**enabled** | **bool** | Publish your own articles at /{username}/p (Dashboard → Posts). Default false. | [optional] 
**rss** | **bool** | Serve an RSS feed of the posts at /{username}/feed.xml. Default true when posts are on. | [optional] 
**per_page** | **int** | Posts per page on the /{username}/p index. Default 10. | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_page_settings_posts import PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPosts

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPosts from a JSON string
pages_theme_request_theme_responsive_mobile_components_page_settings_posts_instance = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPosts.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPosts.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_posts_dict = pages_theme_request_theme_responsive_mobile_components_page_settings_posts_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPosts from a dict
pages_theme_request_theme_responsive_mobile_components_page_settings_posts_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsPageSettingsPosts.from_dict(pages_theme_request_theme_responsive_mobile_components_page_settings_posts_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


