# PagesThemeRequestThemeResponsiveMobileComponentsCommerce


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**money_locale** | **str** | Price number style (locale) | [optional] 
**money_display** | **str** | Currency shown as | [optional] 
**money_decimals** | **str** | Cents in prices | [optional] 
**chip_selected** | **str** | Selected amount chip | [optional] 
**stepper_shape** | **str** | Stepper (- / +) buttons | [optional] 
**week_start** | **str** | Calendar week starts on | [optional] 
**clock** | **str** | Times as | [optional] 
**order_theme** | **str** | Order and member pages look | [optional] 

## Example

```python
from linkyhub_api.models.pages_theme_request_theme_responsive_mobile_components_commerce import PagesThemeRequestThemeResponsiveMobileComponentsCommerce

# TODO update the JSON string below
json = "{}"
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsCommerce from a JSON string
pages_theme_request_theme_responsive_mobile_components_commerce_instance = PagesThemeRequestThemeResponsiveMobileComponentsCommerce.from_json(json)
# print the JSON string representation of the object
print(PagesThemeRequestThemeResponsiveMobileComponentsCommerce.to_json())

# convert the object into a dict
pages_theme_request_theme_responsive_mobile_components_commerce_dict = pages_theme_request_theme_responsive_mobile_components_commerce_instance.to_dict()
# create an instance of PagesThemeRequestThemeResponsiveMobileComponentsCommerce from a dict
pages_theme_request_theme_responsive_mobile_components_commerce_from_dict = PagesThemeRequestThemeResponsiveMobileComponentsCommerce.from_dict(pages_theme_request_theme_responsive_mobile_components_commerce_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


