shader_type canvas_item;
render_mode unshaded;

uniform sampler2D skyline : filter_nearest, repeat_enable;
uniform sampler2D midground : filter_nearest, repeat_disable;
uniform sampler2D aperture : filter_nearest, repeat_disable;
uniform float sky_shift = 0.0;
uniform float midground_shift = 0.0;
uniform bool reduced = false;

void fragment() {
	vec2 uv = UV;
	vec4 base = texture(TEXTURE, uv);
	float opening = texture(aperture, uv).r;
	vec3 depth = base.rgb;
	if (opening > 0.0) {
		float depth_y = clamp(uv.y * 3.0, 0.0, 1.0);
		vec3 distant = texture(skyline, vec2(uv.x + sky_shift, depth_y)).rgb;
		vec4 rooftops = texture(midground, vec2(uv.x + midground_shift, depth_y));
		depth = mix(base.rgb, mix(distant, rooftops.rgb, rooftops.a), opening);
	}

	// Keep practical lights legible and bring the wet pavement behind the fighters.
	float road = smoothstep(0.64, 0.75, uv.y);
	float luma = dot(depth, vec3(0.2126, 0.7152, 0.0722));
	vec3 muted = mix(vec3(luma), depth, 0.73);
	vec3 grade = mix(depth * vec3(0.83, 0.86, 0.94), muted * vec3(0.64, 0.69, 0.79), road);
	float practical = smoothstep(0.65, 0.95, luma) * mix(0.46, 0.22, road);
	grade = mix(grade, depth * 0.91, practical);
	vec3 reduced_grade = mix(depth * vec3(0.81, 0.86, 0.95), muted * vec3(0.69, 0.74, 0.83), road);
	COLOR = vec4(mix(grade, reduced_grade, float(reduced)), base.a);
}
