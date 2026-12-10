# BookingsAvailabilitySetRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**rules** | [**List[BookingsAvailabilitySetRequestRulesInner]**](BookingsAvailabilitySetRequestRulesInner.md) |  | 

## Example

```python
from linkyhub_api.models.bookings_availability_set_request import BookingsAvailabilitySetRequest

# TODO update the JSON string below
json = "{}"
# create an instance of BookingsAvailabilitySetRequest from a JSON string
bookings_availability_set_request_instance = BookingsAvailabilitySetRequest.from_json(json)
# print the JSON string representation of the object
print(BookingsAvailabilitySetRequest.to_json())

# convert the object into a dict
bookings_availability_set_request_dict = bookings_availability_set_request_instance.to_dict()
# create an instance of BookingsAvailabilitySetRequest from a dict
bookings_availability_set_request_from_dict = BookingsAvailabilitySetRequest.from_dict(bookings_availability_set_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


