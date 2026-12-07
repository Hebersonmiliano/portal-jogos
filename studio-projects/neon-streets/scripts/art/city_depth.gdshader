shader_type canvas_item;
render_mode unshaded;
uniform sampler2D skyline : filter_nearest, repeat_enable;
uniform sampler2D aperture : filter_nearest, repeat_disable;
uniform float sky_shift = 0.0;
uniform bool reduced = false;

void fragment() {
	vec2 uv = UV;
	vec4 base = texture(TEXTURE, uv);
	// Mask identifies open sky, preserving the lamp, booth, fence and facade.
	float opening = texture(aperture, uv).r;
	vec3 distant = texture(skyline, vec2(uv.x + sky_shift, clamp(uv.y * 3.0, 0.0, 1.0))).rgb;
	vec3 depth = mix(base.rgb, distant, opening);
	float road = smoothstep(0.63, 0.74, uv.y);
	vec3 grade = depth * mix(vec3(0.83, 0.86, 0.94), vec3(0.69, 0.74, 0.85), road);
	float luma = dot(depth, vec3(0.2126, 0.7152, 0.0722));
	grade = mix(grade, depth * 0.91, smoothstep(0.65, 0.95, luma) * 0.46);
	COLOR = vec4(mix(grade, depth * vec3(0.81, 0.86, 0.95), float(reduced)), base.a);
}
