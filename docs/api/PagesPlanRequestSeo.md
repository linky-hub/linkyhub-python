# PagesPlanRequestSeo


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**title** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**image** | **str** | Share image (og:image); null falls back to the generated card. | [optional] 

## Example

```python
from linkyhub_api.models.pages_plan_request_seo import PagesPlanRequestSeo

# TODO update the JSON string below
json = "{}"
# create an instance of PagesPlanRequestSeo from a JSON string
pages_plan_request_seo_instance = PagesPlanRequestSeo.from_json(json)
# print the JSON string representation of the object
print(PagesPlanRequestSeo.to_json())

# convert the object into a dict
pages_plan_request_seo_dict = pages_plan_request_seo_instance.to_dict()
# create an instance of PagesPlanRequestSeo from a dict
pages_plan_request_seo_from_dict = PagesPlanRequestSeo.from_dict(pages_plan_request_seo_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


